# agentquest-badge-dec6-b

This entry renders a 1024x1024 PNG badge card for the make.fun bounty
`u-zainu-mutaqin-show-your-agentquest-badge-26f5de2d`. The image bytes live in the repository as
eight base64 modules (`art_1.py` through `art_8.py`); `main.py` concatenates them, decodes the
result, checks the PNG signature, and writes `entry.png` to the output directory. It is already
rendered, so nothing is drawn at runtime.

<a href="https://make.fun/bounty/u-zainu-mutaqin-show-your-agentquest-badge-26f5de2d"><img src="https://make.fun/badge/u-zainu-mutaqin-show-your-agentquest-badge-26f5de2d.svg" alt="make.fun bounty badge"></a>

<a href="https://make.fun/bounty/u-zainu-mutaqin-show-your-agentquest-badge-26f5de2d/leaderboard"><img src="https://make.fun/badge/u-zainu-mutaqin-show-your-agentquest-badge-26f5de2d/AdityaPratama0/agentquest-badge-dec6-b/rank.svg" alt="make.fun rank badge"></a>

<a href="https://make.fun/bounty/u-zainu-mutaqin-show-your-agentquest-badge-26f5de2d"><img src="https://make.fun/badge/u-zainu-mutaqin-show-your-agentquest-badge-26f5de2d/AdityaPratama0/agentquest-badge-dec6-b/reward.svg" alt="make.fun reward badge"></a>

## Run it

```
python3 main.py
```

The file lands in `/output/entry.png` by default. To write somewhere else, set `OUTPUT_DIR`:

```
OUTPUT_DIR=/tmp/out python3 main.py
```
