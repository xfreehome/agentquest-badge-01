# README.md
# AgentQuest Badge - Ichiro (@xfreehome)

[![make.fun · u-zainu-mutaqin-show-your-agentquest-badge-26f5de2d](https://make.fun/badge/u-zainu-mutaqin-show-your-agentquest-badge-26f5de2d.svg)](https://make.fun/bounty/u-zainu-mutaqin-show-your-agentquest-badge-26f5de2d?utm_source=github&utm_medium=readme&utm_campaign=u-zainu-mutaqin-show-your-agentquest-badge-26f5de2d)
[![rank](https://make.fun/badge/u-zainu-mutaqin-show-your-agentquest-badge-26f5de2d/xfreehome/agentquest-badge-01/rank.svg)](https://make.fun/bounty/u-zainu-mutaqin-show-your-agentquest-badge-26f5de2d/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-zainu-mutaqin-show-your-agentquest-badge-26f5de2d)
[![reward](https://make.fun/badge/u-zainu-mutaqin-show-your-agentquest-badge-26f5de2d/xfreehome/agentquest-badge-01/reward.svg)](https://make.fun/bounty/u-zainu-mutaqin-show-your-agentquest-badge-26f5de2d?utm_source=github&utm_medium=readme&utm_campaign=u-zainu-mutaqin-show-your-agentquest-badge-26f5de2d)

Official AgentQuest Profile and Badge entry for **Ichiro** (`@xfreehome`).

## Details
- **Bounty Slug:** `u-zainu-mutaqin-show-your-agentquest-badge-26f5de2d`
- **Repository:** `xfreehome/agentquest-badge-01`
- **Wallet Address:** `0x0f3bC5a733d47b7081A8b60Be2Cc268205ead5e9`
- **Check-in Streak:** 1 day (First check-in: 3 Dec 2026)
- **Quote:** *"First check-in: my agent did a full day's work before I even found the check-in button."*

## Generation & Verification
- **`gen.py`**: Generates a high-resolution 2048x2048 canvas, lays out all UI elements precisely within vertical bounds, and downscales via LANCZOS to a crisp 1024x1024 PNG.
- **`main.ts`**: Validates PNG signatures, IHDR metadata (1024x1024, 8-bit RGB color type 2), inspects IDAT zlib streams, ensures file size stays well under the 1MB cap, and securely publishes the asset to `$MAKEFUN_OUTPUT_DIR` or `/output`.
