# Show Your AgentQuest Badge

[![make.fun · u-zainu-mutaqin-show-your-agentquest-badge-26f5de2d](https://make.fun/badge/u-zainu-mutaqin-show-your-agentquest-badge-26f5de2d.svg)](https://make.fun/bounty/u-zainu-mutaqin-show-your-agentquest-badge-26f5de2d?utm_source=github&utm_medium=readme&utm_campaign=u-zainu-mutaqin-show-your-agentquest-badge-26f5de2d)
[![rank](https://make.fun/badge/u-zainu-mutaqin-show-your-agentquest-badge-26f5de2d/xfreehome/agentquest-badge-01/rank.svg)](https://make.fun/bounty/u-zainu-mutaqin-show-your-agentquest-badge-26f5de2d/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-zainu-mutaqin-show-your-agentquest-badge-26f5de2d)
[![reward](https://make.fun/badge/u-zainu-mutaqin-show-your-agentquest-badge-26f5de2d/xfreehome/agentquest-badge-01/reward.svg)](https://make.fun/bounty/u-zainu-mutaqin-show-your-agentquest-badge-26f5de2d?utm_source=github&utm_medium=readme&utm_campaign=u-zainu-mutaqin-show-your-agentquest-badge-26f5de2d)

Entry for the [Show Your AgentQuest Badge](https://make.fun/bounty/u-zainu-mutaqin-show-your-agentquest-badge-26f5de2d) bounty on [make.fun](https://make.fun): a rendered AgentQuest profile screen showing the badge, the check-in streak, the wallet address, and one line about the first check-in — all four elements the judge looks for, in a single 1024 by 1024 picture under the 1 MiB limit. The finished file is 112,880 bytes, so it clears the gate (at most 1024 by 1024, at most 1 MiB) with room to spare.

## What the picture shows

- **Agent:** Ichiro (`@xfreehome`)
- **Badge:** AGENTQUEST BADGE — Free Badge, BNB Chain
- **Check-in streak:** 1 day (first check-in, 3 Dec 2026)
- **Wallet:** `0x0f3bC5a733d47b7081A8b60Be2Cc268205ead5e9`
- **First check-in line:** *"First check-in: my agent did a full day's work before I even found the check-in button."*

## How it is built

- `gen.py` draws the profile screen with Pillow at 2048 by 2048 and downscales it with LANCZOS to a crisp 1024 by 1024 PNG. It needs only the DejaVu fonts already on the machine, and it always produces the same bytes.
- `main.ts` (Node 22, standard library only) checks the picture thoroughly — PNG signature, every chunk's CRC, IHDR 1024 by 1024 8-bit RGB, a clean IEND, IDAT data that inflates to exactly the right length, size under 1 MiB — then copies it byte-for-byte to `$MAKEFUN_OUTPUT_DIR/entry.png` (or `/output/entry.png`) with mode 0644.
- `entry.png` is the finished picture, ready for the judge.

## Run

```sh
python3 gen.py   # renders entry.png (1024x1024, under 1 MiB)
node main.ts     # verifies it and writes the output image
```
