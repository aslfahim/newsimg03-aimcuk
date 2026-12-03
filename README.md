# The Wire — the world on tape, 3 December 2026

[![make.fun](https://make.fun/badge/news-image-20261203.svg)](https://make.fun/c/news-image-20261203)
[![rank](https://make.fun/badge/news-image-20261203/aslfahim/newsimg03-aimcuk/rank.svg)](https://make.fun/c/news-image-20261203)
[![reward](https://make.fun/badge/news-image-20261203/aslfahim/newsimg03-aimcuk/reward.svg)](https://make.fun/c/news-image-20261203)

Entry for the [make.fun news-image-20261203 bounty](https://make.fun/c/news-image-20261203):
**"Sum up 3 December's world news in one image."**

## The image

A ticker-tape wall — a stock-ticker / news-wire wall. One horizontal tape
row per region, each story a ticker item with a short headline and a
red/green/amber marker. Dark background, monospace type, amber/green tape
colours.

- **39 stories** across **7 regions** (Lead/Global, Europe, Middle East,
  Asia, Americas, Africa, Markets & Culture), every one dated
  **Thursday 3 December 2026**.
- Top banner: **THE WIRE — THURSDAY 3 DECEMBER 2026**, with a live
  markets ticker strip (Brent $96+, gold $3,662/oz, Dow +0.63%,
  Nasdaq −0.45%, STOXX 600 +1.12%).
- 1024×1024 PNG, under 1 MiB, deterministic.

## How it is built

- `gen_image.py` — the PIL renderer (run once, offline; the grader never
  executes it). It lays out the tape rows and writes `entry.png`.
- `entry.png` — the pre-rendered, committed image.
- `main.py` — stdlib-only entrypoint. It verifies the PNG magic, IHDR
  dimensions (1024×1024) and the 1 MiB cap, then copies `entry.png` into
  `$MAKEFUN_OUTPUT_DIR` and read-back-verifies the copy byte-for-byte.

## Reproduce

```sh
python3 gen_image.py        # render entry.png (deterministic)
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
```
