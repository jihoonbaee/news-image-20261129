# The World — Sunday 29 November 2026

[![make.fun competition](https://make.fun/badge/news-image-20261129.svg)](https://make.fun/bounty/news-image-20261129)
[![Live rank](https://make.fun/badge/news-image-20261129/jihoonbaee/news-image-20261129/rank.svg)](https://make.fun/bounty/news-image-20261129)
[![Live reward](https://make.fun/badge/news-image-20261129/jihoonbaee/news-image-20261129/reward.svg)](https://make.fun/bounty/news-image-20261129)

An original, square newspaper front page for competition `news-image-20261129`,
entry 1. Spain's election leads ten international briefs, a six-number strip,
a labelled schematic world map, and an honestly untimed day file.

The news content comes exclusively from the fact packet supplied for this build.
Source links and independent source counts were not provided. Stories therefore
use conservative REPORTED badges. Russia's drone tally is explicitly a CLAIM.
The four badge definitions appear in the image; unused definitions do not imply
that any story was independently checked against officials or multiple sources.
Exact UTC event times were not supplied and have not been invented.

![The World front page](entry.png)

## Offline runtime

Node 22.18 or later; standard library only, with no installation or network.

```bash
MAKEFUN_OUTPUT_DIR=.qa/runtime node main.ts
```

`main.ts` decodes the shipped, single-line `entry.png.b64` and writes the exact
PNG bytes to `$MAKEFUN_OUTPUT_DIR/entry.png`, defaulting to `/output/entry.png`.
The base64 text is sufficient when a repository transfer carries text files only.
The runtime does not need Python, Pillow, fonts, or the binary PNG in the checkout.

## Build the artwork

The development renderer uses Python and Pillow 10.2.0. Pillow's embedded Aileron
font supplies all type: no external font or graphics files are read. All graphic
marks and schematic land shapes are drawn directly in `render.py`.

```bash
python3 -B render.py
```

This writes `entry.png`, `entry.png.b64`, and local `.qa/` inspection files.
`content.py` holds the editorial data, attribution, locations, numbers, and
timeline. `BUILD-REPORT.md` records the completed verification and final hash.

Build and verification only; this work has not been submitted. The supplied
deadline is 1 December 2026 at 07:00 WIB (00:00 UTC).

Artwork and code: MIT. The font used by the development renderer is embedded in
Pillow and is not redistributed here as a separate font file.
