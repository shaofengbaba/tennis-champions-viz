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
