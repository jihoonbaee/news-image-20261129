# Build report — The World

Competition: `news-image-20261129` · Entry: **1**

News date: **Sunday 29 November 2026**

Build date: **30 November 2026**

Supplied deadline: **1 December 2026, 07:00 WIB / 00:00 UTC**

Status: **Built and locally verified. Not submitted.**

## Rules and scope

Read the kit's complete `RULES.txt` before writing any project file, including
the full text of long lines that the initial file viewer truncated. The kit was
available at `/home/hatch/workspace/makefun/kits/news-image-20261129/news-image-20261129-kit/news-image-20261129-kit/`.

All artwork and program source were authored in `/tmp/news-image-20261129b`.
No kit starter image or starter source was opened or copied. No other bounty
builds, home instruction files, memory files, or personal files were inspected.
No submission, repository publication, commit, authentication, server judging,
or transcript packaging was performed. No news was fetched or added beyond the
fact packet in the opening prompt.

## Design

Original **1024 × 1024 RGB PNG**, composed as a newspaper front page with warm
paper, dark ink, restrained red accents, and gold highlights. The full news date
appears in a prominent, high-contrast masthead band.

Spain receives the largest headline, a three-line summary, and an oversized
**178 projected seats** panel. Below it are a six-number strip and ten briefs
in a two-column, five-row grid. Each brief has an original line pictogram,
headline, one-line summary, and attribution badge. A labelled schematic map
has eight pins. A two-item day file and the four-category badge legend complete
the page.

The renderer uses 3× supersampling and Pillow's embedded Aileron font; no
external font files, images, map datasets, or downloaded artwork are used.
The acute accent in Sánchez is composed as a vector stroke over the base
glyph, avoiding the embedded font subset's missing-character box. Both the
full-size image and a 300 × 300 preview were visually inspected. Primary
headlines, the date, and the large figures establish the reading hierarchy;
supporting labels are secondary detail. All 105 recorded text boxes also pass
an automatic check for text-to-text overlap and canvas bounds.

## Stories used

Numbers in the first column refer to the user's supplied fact list.

| Fact | Placement | Content retained |
| --- | --- | --- |
| 1 | Lead, number strip, day file | People's Party and Vox majority; Sánchez concedes after eight years; right-wing bloc projected at 178 seats. |
| 2 | Brief | Pakistan to send troops to help defend Saudi Arabia against Houthi attacks. |
| 3 | Brief and number strip | At least ten killed in strikes across Ukraine; Ukraine struck a Russian oil refinery; Russia claims 1,246 drones down. |
| 4 | Brief | Israeli strike at a Gaza clinic killed two MSF security workers. |
| 12 | Brief and number strip | Myanmar military airstrikes killed 60+; Rakhine and Kayah named. |
| 19 | Brief | Ebola deaths exceed 6,000 in DR Congo's worst outbreak. |
| 7 | Brief | DPP won ten of 22 local races; KMT held Taipei. |
| 5, 6 | Combined brief and number strip | M6.7 Kamchatka and M5.0 off Los Angeles. |
| 8 | Brief | SpaceX–Tesla merger nears; combined value could reach about $3.4 trillion. |
| 9 | Brief and day file | WLFI lost over half its value overnight; USD1 briefly traded at $0.94. |
| 10 | Brief | OpenAI countersued Apple, alleging theft of trade secrets. |
| 14 | Number strip | $13.1 billion in U.S. Black Friday online spending, included as the packet's reported economic recap. |

The map labels L.A., Spain, Ukraine, Saudi Arabia, DR Congo, Myanmar, Taiwan,
and Kamchatka. Its positions and land shapes are explicitly schematic.

### Attribution and timing

All ordinary stories are conservatively labelled **REPORTED**. The supplied
packet did not include source links or per-story source counts, so the build
does not assert independent official or multiple-source verification.

Russia's drone count is explicitly attributed to Russia and labelled **CLAIM**.
The Spanish seat figure remains a projection, the merger remains prospective,
and the Apple allegations remain allegations. The footer defines OFFICIAL,
CONFIRMED, REPORTED, and CLAIM; unused categories are definitions, not claims
about the stories.

The day file uses only the supplied relative periods **OVERNIGHT** and
**SUNDAY**. Both entries have `time_utc: None` in `content.py`. The image states
**UTC TIMES NOT SUPPLIED**; no clock times or unsupported event sequence were
invented. All dated editorial entries are 29 November 2026, with no earlier
event presented as a separate day's news.

## Files

| File | Purpose |
| --- | --- |
| `content.py` | Story dates, headlines, summaries, attribution, map pins, numbers, and day file. |
| `render.py` | Original deterministic Pillow renderer. |
| `entry.png` | Final competition image. |
| `entry.png.b64` | Canonical base64 on exactly one line, followed by one newline. |
| `main.ts` | Standard-library Node decoder; writes the shipped bytes without drawing or network. |
| `verify.py` | Offline render, PNG, base64, runtime, layout, and metadata checks. |
| `LICENSE` | MIT, with `SPDX-License-Identifier: MIT` as the first line. |
| `README.md` | Usage and all three requested live make.fun badge images, each linked to the bounty. |
| `.makefun/owner.json` | Exact supplied wallet claim. |
| `.gitignore` | Excludes local QA artifacts and Python caches. |

Local verification evidence is in `.qa/verification.json`; the 300-pixel
preview and text-box measurements are also under `.qa/`.

## Verification results

Final verification command:

```bash
python3 -B verify.py
```

| Check | Result |
| --- | --- |
| Two independent renderer processes | PASS — byte-identical PNG output. |
| `main.ts` executed twice | PASS — both scratch outputs byte-identical to `entry.png`. |
| Runtime working directory independence | PASS — both Node runs launched from their scratch directories. |
| PNG format and dimensions | PASS — PNG, 1024 × 1024 pixels. |
| File size | PASS — **492,853 bytes**, below 1,048,576 bytes. |
| Complete PNG | PASS — signature, chunk lengths, every chunk CRC, image decoding, and final IEND checked. |
| Base64 | PASS — **657,141 bytes**, exactly one line; strict decoding matches the PNG. |
| Text geometry | PASS — 105 text spans, no overlapping text boxes or canvas overflow. |
| Attribution and dates | PASS — ten briefs dated 29 November, attributed drone claim, no invented UTC times. |
| Metadata | PASS — MIT first line, exact wallet, and all three requested linked live badge images. |
| Visual review | Completed at 1024 × 1024 and 300 × 300; missing-glyph defects corrected. |

The PNG from both render processes and both runtime processes has SHA-256:

```text
b104e980deaa4ece8db0067bb9e075cf23bf3a21ca99496d1f17c3e22debbfd7
```

Development environment: Python **3.12.3**, Pillow **10.2.0**, Node **v24.22.1**.
The runtime uses standard Node APIs supported by the kit's Node 22.18+
requirement; it was executed locally with the available Node v24.22.1.

`main.ts` reads its base64 relative to its own location and defaults to
`/output/entry.png`, with `MAKEFUN_OUTPUT_DIR` overriding the destination.
It needs only `main.ts` and `entry.png.b64` in the shipped repository. It does
not read `entry.png` or invoke the renderer at runtime. The final renderer and
runtime made no network calls.

These are local artifact checks, not a make.fun server grade or transcript-gate
result. The build is complete and no submission was attempted.
