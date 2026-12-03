import * as fs from 'fs';
import * as path from 'path';
import * as zlib from 'zlib';
import * as crypto from 'crypto';

interface PngHeader {
  width: number;
  height: number;
  bitDepth: number;
  colorType: number;
}

function parsePngHeader(buffer: Buffer): PngHeader {
  // Check PNG signature
  const pngSignature = Buffer.from([137, 80, 78, 71, 13, 10, 26, 10]);
  if (!buffer.subarray(0, 8).equals(pngSignature)) {
    throw new Error("Invalid PNG signature");
  }

  // Find IHDR chunk
  let offset = 8;
  while (offset < buffer.length) {
    const length = buffer.readUInt32BE(offset);
    const type = buffer.subarray(offset + 4, offset + 8).toString('ascii');
    
    if (type === 'IHDR') {
      const width = buffer.readUInt32BE(offset + 8);
      const height = buffer.readUInt32BE(offset + 12);
      const bitDepth = buffer.readUInt8(offset + 16);
      const colorType = buffer.readUInt8(offset + 17);
      return { width, height, bitDepth, colorType };
    }
    
    offset += 12 + length; // length(4) + type(4) + data(length) + crc(4)
  }

  throw new Error("IHDR chunk not found");
}

function verifyAndOutput() {
  const filePath = path.resolve('entry.png');
  
  if (!fs.existsSync(filePath)) {
    console.error(`Error: ${filePath} does not exist.`);
    process.exit(1);
  }

  const fileBuffer = fs.readFileSync(filePath);
  const fileSize = fileBuffer.length;

  // Size limit check (1MB)
  if (fileSize > 1048576) {
    console.error(`Error: File size ${fileSize} exceeds 1MB limit.`);
    process.exit(1);
  }

  // Parse and validate PNG header
  const header = parsePngHeader(fileBuffer);
  if (header.width !== 1024 || header.height !== 1024) {
    console.error(`Error: Invalid dimensions ${header.width}x${header.height}. Expected 1024x1024.`);
    process.exit(1);
  }
  if (header.bitDepth !== 8 || header.colorType !== 2) {
    console.error(`Error: Invalid color type or bit depth. Expected 8-bit RGB (type 2).`);
    process.exit(1);
  }

  // Gather IDAT chunks and verify zlib inflation
  let offset = 8;
  const idatBuffers: Buffer[] = [];
  while (offset < fileBuffer.length) {
    const length = fileBuffer.readUInt32BE(offset);
    const type = fileBuffer.subarray(offset + 4, offset + 8).toString('ascii');
    
    if (type === 'IDAT') {
      idatBuffers.push(fileBuffer.subarray(offset + 8, offset + 8 + length));
    }
    
    offset += 12 + length;
  }

  const combinedIdat = Buffer.concat(idatBuffers);
  try {
    zlib.inflateSync(combinedIdat);
  } catch (err) {
    console.error(`Error: IDAT chunk data is not valid zlib compressed data:`, err);
    process.exit(1);
  }

  // Compute SHA256 hash
  const fileHash = crypto.createHash('sha256').update(fileBuffer).digest('hex');
  console.log(`Verified PNG: ${fileSize} bytes, SHA256: ${fileHash}`);

  // Output destination setup
  const outputDir = process.env.MAKEFUN_OUTPUT_DIR || '/output';
  if (!fs.existsSync(outputDir)) {
    fs.mkdirSync(outputDir, { recursive: true });
  }

  const destPath = path.join(outputDir, 'entry.png');
  fs.copyFileSync(filePath, destPath);
  fs.chmodSync(destPath, 0o644);
  console.log(`Successfully written to ${destPath} with permissions 0644`);
}

verifyAndOutput();
