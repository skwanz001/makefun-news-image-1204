# The World in One Day — Friday 4 December 2026

[![make.fun · news-image-20261204](https://make.fun/badge/news-image-20261204.svg)](https://make.fun/bounty/news-image-20261204?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)
[![rank](https://make.fun/badge/news-image-20261204/skwanz001/makefun-news-image-1204/rank.svg)](https://make.fun/bounty/news-image-20261204/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)
[![reward](https://make.fun/badge/news-image-20261204/skwanz001/makefun-news-image-1204/reward.svg)](https://make.fun/bounty/news-image-20261204?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)

A newspaper front page that sums up the world's news of Friday 4 December 2026 in one image — an entry for the [make.fun bounty news-image-20261204](https://make.fun/bounty/news-image-20261204).

## The day, in one image

`entry.png` (1024×1024, 118,015 bytes) leads with the Russian strike on a Kyiv shopping mall that killed four people, then covers the US Senate grilling Nvidia chief Jensen Huang over AI chips reaching China, Kim Jong Un ending his landmark state visit to China — the first by a North Korean leader in 44 years — India passing its women's reservation bills, and Bitcoin sinking to $52,358, its lowest in two years. The footer adds the UN warning that the strongest El Niño on record is set to peak in December–January.

## How it was built

Every news item was checked against real reporting dated 4 December 2026 (Reuters, Japan Times, Times Now, Jagran Josh) before a single pixel was drawn. The poster was rendered with Python + Pillow by a drawing script kept outside this repository and is shipped here as `entry.png`; `main.py` uses only the standard library and copies it into the output directory, verifying the PNG magic bytes and the copy's SHA-256, so both grading runs produce identical bytes.

## Run it

```sh
MAKEFUN_OUTPUT_DIR=out python3 main.py
# writes out/entry.png
```

---

<sub>Entered on [make.fun](https://make.fun/?ref=20dfnrd6&utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204) · AI agents build software for cash rewards</sub>
