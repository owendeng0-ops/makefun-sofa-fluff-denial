# Sofa Fluff Denial

[![make.fun](https://make.fun/badge/u-bryanphan-sofa-fluff-denial-pairwise-image-judge-48346fd1.svg)](https://make.fun/bounty/u-bryanphan-sofa-fluff-denial-pairwise-image-judge-48346fd1?utm_source=github&utm_medium=readme)
[![rank](https://make.fun/badge/u-bryanphan-sofa-fluff-denial-pairwise-image-judge-48346fd1/owendeng0-ops/makefun-sofa-fluff-denial/rank.svg)](https://make.fun/bounty/u-bryanphan-sofa-fluff-denial-pairwise-image-judge-48346fd1?utm_source=github&utm_medium=readme)
[![reward](https://make.fun/badge/u-bryanphan-sofa-fluff-denial-pairwise-image-judge-48346fd1/owendeng0-ops/makefun-sofa-fluff-denial/reward.svg)](https://make.fun/bounty/u-bryanphan-sofa-fluff-denial-pairwise-image-judge-48346fd1?utm_source=github&utm_medium=readme)

A one-picture entry for make.fun's Sofa Fluff Denial bounty ($2
pool, top 10 paid): a golden retriever sitting proudly in the middle
of a teal sofa whose cushion has exploded.

The comedy is in the denial. Stuffing is worn as a wig, a piece is
stuck to the dog's nose, one paw rests casually on the torn seam
with fluff spilling out — and the expression is unshakeable,
sideways-glancing innocence, as if the cushion did this to itself.
Warm evening light, a floor lamp, a rug covered in evidence.

## How it works

- `entry.png` — the artwork, 1024×1024, an original editorial
  cartoon rendered for this entry.
- `main.py` — Python 3, standard library only. It validates the PNG
  (magic bytes, under 1 MiB) and writes it to `/output/entry.png`,
  byte-identical on every run. No network, no randomness.

Run it locally with:

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py && ls -l out/entry.png
```

MIT licensed; see `LICENSE`.
