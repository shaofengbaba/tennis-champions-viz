# Validation — 2026-12-03

## Data audit: PASS
- Original uploaded ATP ZIP: 57 annual CSVs, 194,996 rows, 49 original fields; no duplicate tournament/match number keys.
- 6,764 distinct selected-player matches; exact selected match-ID set matches the original archive; 1,820 Slam records.
- 6,995 player-perspective rows; no duplicate player/match keys.
- 273 matrix cells; 158 no record, 4 no Slam entry, 51 zero titles, 60 positive titles.
- 373 observed Slam entries; 94 titles agree across match, entry, matrix, summary, tournament, and surface tables (each scope separately).
- 653 surface groups; recalculated weighted numerators and denominators agree; player career totals and all tied peak windows agree.
- 231 direct rivalry records; 229 played; 75 played Slam meetings.

## Browser smoke test (Chromium, embedded local files): PASS
- Default overview renders four views, 273 cells and 94 titles.
- Nadal 2008 matrix cell: two titles; selected player/year propagate; career endpoint stays 22; Clay title efficiency 1/1.
- All-event rivalry count = 229; Wimbledon filter forces Slam scope, Nadal 2008 = 1 title and lifetime Wimbledon total = 2.
- Ace metric: Agassi 1986 missing; Alcaraz 1986 no record.
- Next generation preset selects five players and switches to age; Alcaraz endpoint = 4.
- Network node selects player and updates career; network edge keyboard Enter selects two players.
- Year selectors, empty network (Carpet/2024), actual mouse drag on brush handle, and Reset work.
- No uncaught page errors in these scenarios; mobile 390px page width fits viewport with internal chart scroll.
- Node syntax checks passed for every JS module.

## Not yet verified
Actual network-served module/CSV requests, real GitHub Pages deployment, cross-browser behavior, full accessibility audit, independent ATP official record validation, teammate's code review. Local HTTP navigation was blocked in this environment; embedded tests used the exact local assets but replaced CSV fetch with local parsing and combined module bodies. Re-run standard browser test on your Mac or check the deployed page manually. No predictive model was trained.

## Editorial UI regression — December 3, 2026

- Existing `validate_data.py`: PASS. 273 matrix cells, 6,764 matches, 6,995 player rows, 373 entries, 94 titles, 653 surface groups, 229 played rivalries (75 Slam).
- Existing `browser_test.py --embedded`: PASS in Chromium; all scripted assertions, including keyboard activation of curved network edges, passed, with no page errors. At 390px the document width was 390px.
- Normal HTTP navigation: blocked by the execution environment (`ERR_BLOCKED_BY_ADMINISTRATOR`). Public GitHub Pages loading and cross-browser testing are not verified.
- CSV files in the redesign are byte-identical to the original complete website package.

## Centre Court narrative edition — December 4, 2026
- Original archive and V2 audit: PASS; featured final score, 297 minutes and 218/204 points independently recomputed from match statistics.
- Chromium embedded regression: PASS, including both quiz choices, story prompts, tournament tickets, featured match selection, existing linked views, keyboard interaction and Reset; no uncaught page errors. Mobile document width 390px.
- External archive photograph deliberately blocked in embedded testing; local fallback rendered. Actual photo delivery, public GitHub Pages HTTP loading, and cross-browser compatibility remain unverified.

## Motion & photography update (2026-12-04)
- `python tests/validate_data.py`: PASS (273 cells, 94 titles, 229 played rivalries and 2019 Wimbledon score and points).
- `python tests/browser_test.py --embedded`: PASS including seven player selectors, four venue selectors, active-state feedback, season playback advancing from 1986, pause stability, reset cancellation, motion toggle, existing linked-view regression tests and 390px mobile width.
- Photo source pages and author/license metadata checked on Commons. The image binaries are not included: outbound Wikimedia requests are unavailable in this environment. Embedded tests explicitly blocked photo hosts, proving the fallback labels, court diagrams and functional controls render even when photos fail. Successful online image delivery has NOT been tested. The optional cache script has been syntax-checked but its network downloads must be run and checked by the team.
- Direct HTTP browser test returned ERR_BLOCKED_BY_ADMINISTRATOR on localhost. GitHub Pages deployment has not been performed here. Embedded testing loaded the actual source and CSV text, not a deployed website.
