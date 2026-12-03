// AgentQuest Badge entry — main.ts (Node 22, standard library only).
//
// Verifies the entry image (entry.png, 1024x1024, 8-bit RGB, at most 1 MiB)
// sitting beside this file, then copies it byte-for-byte to the output
// directory and makes the copy world-readable (0644). Deterministic: the
// same input always yields the same output bytes, because the copy is
// verbatim and the program never touches the network or the clock.

import { chmodSync, copyFileSync, existsSync, mkdirSync, readFileSync, statSync } from "node:fs";
import { createHash } from "node:crypto";
import { join, resolve } from "node:path";
import { inflateSync } from "node:zlib";

const MAX_BYTES = 1048576;
const MAX_SIDE = 1024;
const PNG_MAGIC = [0x89, 0x50, 0x4e, 0x47, 0x0d, 0x0a, 0x1a, 0x0a];

const sourcePath = resolve("entry.png");
const outDir = process.env.MAKEFUN_OUTPUT_DIR ?? "/output";
const outPath = join(outDir, "entry.png");

function die(reason: string): never {
  console.error(`entry.png rejected: ${reason}`);
  process.exit(1);
}

if (!existsSync(sourcePath)) die(`no entry.png beside main.ts (${sourcePath})`);

const png = readFileSync(sourcePath);
if (png.length > MAX_BYTES) {
  die(`is ${png.length} bytes, over the ${MAX_BYTES} byte cap`);
}

for (let i = 0; i < PNG_MAGIC.length; i++) {
  if (png[i] !== PNG_MAGIC[i]) die("does not start with the PNG signature");
}

// Walk the chunks, checking each CRC and collecting what the gate needs:
// the IHDR dimensions, the IDAT payloads, and proof the file ends cleanly.
let pos = 8;
let seenIhdr = false;
let seenIend = false;
let width = 0;
let height = 0;
let depth = 0;
let colour = 0;
const idatParts: Buffer[] = [];

while (pos + 8 <= png.length) {
  const len = png.readUInt32BE(pos);
  const kind = png.toString("ascii", pos + 4, pos + 8);
  const dataFrom = pos + 8;
  const dataTo = dataFrom + len;
  if (dataTo + 4 > png.length) die(`chunk ${kind} runs past the end of the file`);
  const stored = png.readUInt32BE(dataTo);
  const actual = crc32(png.subarray(pos + 4, dataTo));
  if (stored !== actual) die(`chunk ${kind} has a bad CRC`);
  if (kind === "IHDR") {
    seenIhdr = true;
    width = png.readUInt32BE(dataFrom);
    height = png.readUInt32BE(dataFrom + 4);
    depth = png[dataFrom + 8];
    colour = png[dataFrom + 9];
  }
  if (kind === "IDAT") idatParts.push(png.subarray(dataFrom, dataTo));
  if (kind === "IEND") {
    seenIend = true;
    if (dataTo + 4 !== png.length) die("has trailing bytes after IEND");
  }
  pos = dataTo + 4;
}

if (!seenIhdr) die("has no IHDR chunk");
if (!seenIend) die("has no IEND chunk");
if (pos !== png.length) die("is truncated or has junk after the last chunk");
if (width !== MAX_SIDE || height !== MAX_SIDE) {
  die(`is ${width}x${height}, expected ${MAX_SIDE}x${MAX_SIDE}`);
}
if (depth !== 8 || colour !== 2) {
  die(`is ${depth}-bit colour type ${colour}, expected 8-bit RGB (colour type 2)`);
}

// The pixel data must decode to exactly one filter byte plus width*3 bytes
// per scanline, or the PNG is not really a whole 1024x1024 RGB image.
let raw: Buffer;
try {
  raw = inflateSync(Buffer.concat(idatParts));
} catch {
  die("IDAT data does not inflate");
}
if (raw.length !== height * (1 + width * 3)) {
  die(`inflated image data is ${raw.length} bytes, expected ${height * (1 + width * 3)}`);
}

const before = createHash("sha256").update(png).digest("hex");
mkdirSync(outDir, { recursive: true });
copyFileSync(sourcePath, outPath);
// A partial copy would still pass the byte count below only by luck, so
// check the size first: it must equal the input size exactly.
if (statSync(outPath).size !== png.length) die("output copy is shorter than the input");
chmodSync(outPath, 0o644);
const after = createHash("sha256").update(readFileSync(outPath)).digest("hex");
if (after !== before) die("output copy does not match the input bytes");

console.log(`entry.png ${width}x${height} ${png.length} bytes sha256 ${after} -> ${outPath}`);

// CRC-32 (IEEE) over a Buffer.
function crc32(buf: Buffer): number {
  let table: Uint32Array | undefined = (crc32 as any).table;
  if (!table) {
    table = new Uint32Array(256);
    for (let n = 0; n < 256; n++) {
      let c = n;
      for (let k = 0; k < 8; k++) c = c & 1 ? 0xedb88320 ^ (c >>> 1) : c >>> 1;
      table[n] = c >>> 0;
    }
    (crc32 as any).table = table;
  }
  let crc = 0xffffffff;
  for (const byte of buf) crc = table[(crc ^ byte) & 0xff] ^ (crc >>> 8);
  return (crc ^ 0xffffffff) >>> 0;
}
