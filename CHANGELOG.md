# Changelog

## 2026-12-06

Second reading. The first one, of 11 November, stays in the history (commit `8a7138a`). 154 families (86 new), 334 pages, 217 links (114 new).

- 200 Hugging Face cards read at their revision of 6 December: 107 new since 11 November, 72 caught up, 21 changed. Second starting point: the community list kept by MiniMax (`MiniMaxAI/ecosystem`).
- Every page read and every family created on 6 December carries `since_previous` (`new`, `added`, `changed`; `new` for a family); pages of 11 November left as they were carry none; two of them carry `unreachable_on`. `data/families.json` gains `previous_read_date`.
- `NEWS.md` and `NOUVEAUTES.fr.md`: what appeared or changed since 11 November, by branch.
- `OUTILS.fr.md`: ComfyUI and its docs, Wan2GP, Pinokio, GitHub, Civitai, official settings, long-take techniques, Artificial Analysis and arena.ai leaderboards of the day.
- `scripts/merge_2026_12_06.py`: merges the reading of 6 December into `data/families.json` (run once on the data of 11 November). `scripts/build.py`: marks, French family names, per-page read date, news files.
- Quotes checked again: 1,207 exact, 0 missing, 9 unreadable (two cards now HTTP 401).

## 2026-11-11

First version. 68 families, 155 pages read on 11 November 2026 (123 Hugging Face model cards, 32 other pages), 103 links.

- Map in English and French (`MAP.md`, `MAP.fr.md`), tables (`TABLES.md`, `TABLES.fr.md`), sources with quotes (`SOURCES.md`).
- Source data in `data/families.json`, format in `data/SCHEMA.md`.
- `scripts/build.py`, `scripts/check_quotes.py`, `scripts/fetch_hf.py`.
