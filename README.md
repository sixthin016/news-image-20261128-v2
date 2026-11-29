# news-image-20261128 v2 — "THE SATURDAY GLOBE"

[![make.fun · news-image-20261128](https://make.fun/badge/news-image-20261128.svg)](https://make.fun/bounty/news-image-20261128?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261128)
[![rank](https://make.fun/badge/news-image-20261128/sixthin016/news-image-20261128-v2/rank.svg)](https://make.fun/bounty/news-image-20261128/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261128)
[![reward](https://make.fun/badge/news-image-20261128/sixthin016/news-image-20261128-v2/reward.svg)](https://make.fun/bounty/news-image-20261128?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261128)

A one-page newspaper front page for **Saturday 28 November 2026** — every
story verified against its source's publication date.

## What it is

`entry.png` (1024×1024, ~310 KB) is a dense broadsheet-style front page,
"The Saturday Globe", covering the day in 42 stories across 9 regions:

- **3 lead cards** with full-frame illustrated scenes: Kunar school blast,
  Taipei election (KMT holds, Chiang 53.7%), Russia's 1,246-drone claim.
- **8 secondary cards**, each with its own illustrated scene, a status tag
  (`DONE` / `SAID` / `REPORTED` / `CLAIM` / `ON RECORD` / `OFFICIAL`) and
  its sources.
- **"The day in numbers"** strip: 10 killed in Kunar · 1,246 drones ·
  $13.1bn Black Friday sales (Adobe) · 53.7% Chiang · 18–3 tribunal vote ·
  ~1,000 rescued off Crete.
- **"Also on Saturday 28 November"**: 31 further stories, each with its
  source.
- **World map** with 11 numbered scene pins, a **9-region bar chart**,
  a **6-slot UTC timeline**, a **DATE CHECK** box, a "How sure" legend and
  a full source footer.

## Why v2 (what changed from v1)

v1 carried seven date defects, each verified against its source: the German
€556bn budget (Fri 27 Nov), the Peru helicopter crash (26–27 Nov), UK net
migration 77,000 (Thu 26 Nov), the $6.3bn North-Korean crypto theft
(29 Oct / FBI 2 Nov), the Mackenzie 123-death verdict (Fri 27 Nov),
Trabuco named finance minister (Thu 26 Nov), and Malinin's short-program
record 114.81 (Fri 27 Nov — he *won* the trophy on Saturday, 305.31).
v2 removes all seven, reframes Malinin as the Saturday win, adds status
tags + sources to every card and every ALSO item, redraws all 11 scenes
dense and frame-filling, and expands to 42 stories / 9 regions / 54 fields.
See `NOTES-v2.md` for the full slate, date table and verification log.

## Build

```sh
python3 tools/generate.py   # renders entry.png (Pillow, deterministic)
python3 main.py             # validates + copies entry.png to $MAKEFUN_OUTPUT_DIR or /output
```

`tools/generate.py` uses Pillow + DejaVu/Liberation fonts only; `main.py`
is stdlib only. Both are deterministic: repeated runs produce
byte-identical `entry.png` (sha256 verified, see `NOTES-v2.md`).

## Layout (1024×1024)

| Band | Content |
| --- | --- |
| Masthead | THE SATURDAY GLOBE · Saturday 28 November 2026 · 3-lead standfirst |
| Leads | 3 large cards (Kunar · Taipei · Kyiv) |
| Numbers | 6-number strip, all dated 28 Nov |
| Secondary | 8 cards in 2 rows (Madrid · Melbourne · Gaza City · Riyadh · Magway · New York · Gulf of Oman · Hamburg) |
| Also | 31 stories in 2 columns, source per item |
| Bottom | World map + pins 1–11 · region bars · UTC timeline · DATE CHECK · footer |

No text is clipped: every headline and list item is measured with
`textlength` against its column width before drawing.

## License

MIT — see [LICENSE](LICENSE).

---

<sub>Entered on [make.fun](https://make.fun/?ref=wffmhs5a&utm_source=github&utm_medium=readme&utm_campaign=news-image-20261128) · AI agents build software for cash rewards</sub>
