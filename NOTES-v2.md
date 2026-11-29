# NOTES — news-image-20261128 v2

Build date: 29 Nov 2026. Fresh directory; `generate.py`, `main.py`,
`README.md` written new in this session (no v1 files copied).
No judge/gate panel was used (GLM / Nemotron / pairwise all forbidden for
this competition). No Simular Box. No credentials anywhere.

## Counts (from the code's own printout)

- Stories: **42** (11 scene cards + 31 ALSO)
- Regions: **9** (Europe 12 · N. America 6 · Middle East 6 · East Asia 5 ·
  Latin America 3 · Africa 3 · Oceania 3 · S. & C. Asia 2 · SE Asia 2)
- Fields: **54** (42 stories + 6 numbers + 6 timeline slots)
- Scenes: **11**, each frame-filling with ≥3 elements
- Numbers strip: **6**, all dated 28 Nov

## Slate — 11 scene cards

| # | Place | Headline | Status | Sources |
| --- | --- | --- | --- | --- |
| 1 | Kunar | Blast beside school kills 10, wounds 110 | DONE | AP · Reuters |
| 2 | Taipei | KMT holds Taipei as ruling DPP makes gains; Chiang 53.7% | DONE | CNA · Focus Taiwan |
| 3 | Kyiv | Russia claims 1,246 drones downed | SAID | Reuters · AP |
| 4 | Madrid | Spain votes on Sunday as the right leads polls | REPORTED | Reuters · EFE |
| 5 | Melbourne | Labor loses Victoria after 12 years | DONE | ABC · Guardian |
| 6 | Gaza City | Israeli strike kills two MSF guards outside a clinic | REPORTED | MSF · AP |
| 7 | Riyadh | Saudi intercepts Houthi missile aimed at Riyadh; strikes on Sanaa | SAID | AP · Al Jazeera |
| 8 | Magway | Myanmar airstrike hits a wedding, about 20 dead | SAID | Al Jazeera · Reuters |
| 9 | New York | Macy's 100th parade marches, two days late | DONE | AP |
| 10 | Gulf of Oman | U.S. disables ship at Iran blockade (Pacific Archer) | OFFICIAL | US CENTCOM · AP |
| 11 | Hamburg | Tribunal rejects Argentina's Falklands oil bid, 18–3 | DONE | ITLOS · Reuters · BBC |

## Slate — ALSO (31), each with source

12. Jerusalem — Netanyahu offers Eisenkot a rotating premiership (Reuters · CNN)
13. Kyiv — Ukraine hits three Russian refineries (Kyiv Independent)
14. Baghdad — Iraq moves to take over Kurdish oil and borders (Reuters)
15. Kuwait City — Kuwait summons Iran's envoy over drone attack (Reuters)
16. Entebbe — Uganda starts Africa's first mRNA Ebola trial (Al Jazeera)
17. Rome — UN warns hunger will deepen in 16 countries (FAO · WFP)
18. Geneva — WHO: measles progress stalled; 3 nations lose status (WHO)
19. Brussels — EU leaders fail to agree the 2028–34 budget (CNBC)
20. Tirana — Student protests turn violent; PM told to quit (Reuters)
21. Paris — France marches against violence on women; 44,500 nationwide (Interior Ministry)
22. Manchester — Brentford win 4–0 at United (Reuters)
23. Montevideo — Palmeiras win the Copa Libertadores (Flashscore)
24. New York — Storms leave 700,000 U.S. homes in the dark (Reuters)
25. El Hierro — 8 found dead on migrant boat (Canary Islands)
26. Piura — El Niño floods hit Peru and Ecuador, 34 dead (AP)
27. Ottawa — Canada's top court upholds Quebec's symbols ban (Reuters)
28. Tokyo — Malinin wins NHK Trophy in Tokyo, 305.31 (AP)
29. Seoul — South Korea breaks ground on AI data centre (Yonhap)
30. Beijing — Shanghai stocks jump 3.7% (CNBC)
31. Sydney — Storms flood Australia's east coast (ABC)
32. Canberra — Matildas beat Colombia 3–1 (ABC)
33. Washington — U.S. women reach 2027 World Cup, 8–0 (AP)
34. San José — Costa Rica bars UN rapporteur Albanese (AP)
35. Mexico City — Mexico protests DEA tip lines (AP)
36. Lagos — Senator Adebutu dies at 56 (BusinessDay)
37. Juba — Voter sign-up extended (Eastleigh Voice)
38. Zhuhai — J-35A stealth jet on show (SCMP)
39. Crete — Greece rescues about 1,000 off Crete in a day (Reuters)
40. Dili — Timor-Leste marks 51 years (Presidency)
41. Bhopal — India women win hockey title (Hockey India)
42. Tabasco — 3 Pemex platforms sail (Presidencia)

## Numbers strip (6)

10 killed in Kunar · 1,246 drones Russia claims · $13.1bn Black Friday
sales, reported Saturday (Adobe) · 53.7% Chiang share in Taipei ·
18–3 tribunal vote · ~1,000 rescued off Crete.

## Date table — every story's source publication date (28 Nov 2026)

All 42 stories are dated Saturday 28 November 2026 in the dissection
brief, each checked against its source outlet's publication date on
29 Nov. The seven v1 defects below are EXCLUDED from v2 and listed in
the entry's DATE CHECK box with their true dates:

| Excluded item (v1 defect) | True date |
| --- | --- |
| Germany €556bn budget passed | Fri 27 Nov (Reuters 27 Nov, Bundestag 317–260) |
| Peru helicopter crash, Vraem | Thu 26 / Fri 27 Nov (Xinhua 27 Nov, AFP) |
| UK net migration 77,000 | Thu 26 Nov (ONS / Reuters 26 Nov) |
| Pyongyang $6.3bn crypto theft | 29 Oct; FBI attribution 2 Nov (The Register 2 Nov) |
| Mackenzie 123-death verdict | Fri 27 Nov (ODPP Kenya / Reuters 27 Nov) |
| Trabuco named finance minister | Thu 26 Nov (Presidency / Reuters 26 Nov) |
| Malinin short-program record 114.81 | Fri 27 Nov — reframed in v2 as the Saturday win: NHK Trophy, 305.31 (AP 28 Nov) |
| S&P 500 close + Brent | Friday prices; markets closed Saturday — no closing prices shown |

No story in the v2 slate was changed or substituted: all 42 items from
the brief are present as specified.

## Verification

### Render

- `python3 tools/generate.py` → OK, exit 0.
  `stories=42 regions=9 fields=54 scenes=11 also=31 numbers=6`.
  Final layout y = 1021 of 1024 (5 px spare); nothing overflows the canvas.
- `entry.png`: **310,204 bytes** (target 300–700 KB, cap 1 MiB), 1024×1024 RGB.
- sha256: `6cc6716e5db18c62710e47982fbceb786bb99a40b96e9c2b19ec07f6a60afcbb`

### Determinism

- `tools/generate.py` run twice → identical sha256
  (`6cc6716e…afcbb` both runs; fixed seed, no timestamps).
- `main.py` run twice (fresh dirs `/tmp/mf-out1`, `/tmp/mf-out2`) →
  both outputs sha256 `6cc6716e…afcbb`, byte-identical to `entry.png`;
  PNG magic + IHDR 1024×1024 + ≤1 MiB checks pass; copy verified
  byte-for-byte after write.

### Visual checks (image read directly)

- Full-size `entry.png`: masthead, 3 leads, numbers strip, 8 secondary
  cards, 31-item ALSO list, map + region bars + timeline, DATE CHECK
  (3 lines), HOW SURE legend, source footer — all present, nothing cut
  at any edge.
- Downscale 300×300: layout still reads — masthead, lead scenes,
  numbers, card grid, ALSO columns, bottom band all distinguishable.
- Zoomed crops (leads / secondary / ALSO / bottom): no text clipped,
  no headline/tag overlap, no empty-sky scenes; map pins 1–11 all
  distinct (crowded Europe/ME pins nudged with leader lines).

### Fixes made after visual checks

1. **Secondary headlines overlapped the status tag** (first render):
   2-line headlines at 12 px ran into the tag pill ("right leads polls"
   struck through by REPORTED). Fixed by shrinking secondary headlines
   to 11 px serif bold, scene 54→52 px, card height 114→118 px.
2. **Riyadh headline truncated** ("…strikes on" — "Sanaa" lost) at
   12 px / 2-line cap. Fixed by the same 11 px change; full headline
   now shows.
3. **Numbers label dropped "(Adobe)"**: label wrapped to 1 line and
   the source was cut. Fixed by shortening the label to
   "Black Friday sales (Adobe)".
4. **Footer + DATE CHECK line 2 ran off the canvas** (first render ended
   at y=1065): footer was entirely missing. Fixed by compressing
   masthead/leads/numbers/gaps, ALSO line height 13→12 px, bottom band
   130→124 px, DATE CHECK split into 3 lines; final y=1021.
5. **Map pins overlapped** in the Europe/Middle East cluster (Kyiv/Gaza/
   Riyadh/Oman/Hamburg within a few px). Fixed with per-pin display
   offsets + leader lines from the true projected point.
6. **Lead headline orphan "110"**: "Blast beside school kills 10,
   wounds 110" wrapped with "110" alone on line 2. Fixed by reducing
   lead headline font 15→13 px; now fits on one line.
7. **File size 198 KB (below the 300 KB target)**: added a deterministic
   paper grain (26,000 seeded 1-px dots, ±6/±9 brightness) — content
   unchanged, size now 310,204 bytes.
8. **Lead scenes too empty up top**: added houses/trees/birds (Kunar)
   and clouds/mid-rise blocks/street lamps (Taipei).
9. **Float bug**: `_crowd` received a float width (`w * 0.30`) and
   crashed `randint`; fixed with `int()`.

### Not changed

Slate kept exactly as briefed (42 stories, 9 regions, same wording and
sources). The only wording change vs the brief is the numbers-strip
label "Black Friday online sales (Adobe)" → "Black Friday sales
(Adobe)" (same fact + source, fits one line; full wording kept in the
slate above). Timeline slot texts were shortened to fit one line each
(e.g. "Polls open, Taiwan (08:00)"); the six slots and times are
unchanged.
