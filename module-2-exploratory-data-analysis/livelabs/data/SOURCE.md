# Data Sources — Module 2 Lecture/Lab Demos

Shared demo data for lecture/lab days (and any later day that wants a
running example) — never the project's own 4 domains (see `DATASET.md`'s
"never reuse" rule).

## `penguins.csv` — Palmer Station LTER penguin measurements

**344 rows, 8 columns.** Real biological measurements — species, island,
bill length/depth, flipper length, body mass, sex, year — for 3 penguin
species across 3 islands in the Palmer Archipelago, Antarctica.

**License**: CC0 1.0 Universal (public domain dedication), via the
`palmerpenguins` Python package (`pip install palmerpenguins`,
`allisonhorst/palmerpenguins` on GitHub) — original data courtesy of
Dr. Kristen Gorman and the Palmer Station Long Term Ecological Research
Network.

Generated once via `load_penguins()` from that package and saved here as
a plain CSV (`df.to_csv("penguins.csv", index=False)`) so lecture code
can load it with a plain `pd.read_csv()`, matching how a Fellow will
actually load the project's own data — no extra pip package required to
follow along.

**Real missing values, exactly as published, not modified**: `sex` has
11 missing rows; `bill_length_mm`, `bill_depth_mm`, `flipper_length_mm`,
and `body_mass_g` each have 2 missing rows (the same 2 rows across all
four — both from birds with no morphological measurements taken at all).

| Column | Type | Notes |
|---|---|---|
| `species` | string | Adelie, Chinstrap, or Gentoo |
| `island` | string | Torgersen, Biscoe, or Dream |
| `bill_length_mm` | float | 2 missing |
| `bill_depth_mm` | float | 2 missing |
| `flipper_length_mm` | float | 2 missing |
| `body_mass_g` | float | 2 missing |
| `sex` | string | male/female, 11 missing |
| `year` | int | 2007-2009 |

## `earthquakes.csv` — USGS Earthquake Catalog (January 2024, magnitude 2.5+)

**2,107 rows, 22 columns.** Real seismic events for January 2024 with
magnitude ≥ 2.5, pulled directly from the USGS FDSNWS event API
(`earthquake.usgs.gov/fdsnws/event/1/query`).

**License**: U.S. Government Work — public domain (17 U.S.C. §105), per
USGS's own terms — same legal basis as the project's own FEMA/CMS
sources.

Fetched once via:
```
https://earthquake.usgs.gov/fdsnws/event/1/query?format=csv&starttime=2024-01-01&endtime=2024-01-31&minmagnitude=2.5&orderby=time
```
saved as-is, no columns dropped or modified. A live query against the
same endpoint will return different/more rows over time (the catalog
gets revised) — this snapshot is what every Module 2 lecture/lab should
reference for reproducible numbers, not a fresh live pull.

**Real, verified skew** (via `df["col"].skew()`): `depth` is heavily
right-skewed (skew ≈ 3.17 — most quakes are shallow, a long tail of much
deeper ones) — the module's own chart-best-practices/right-skew teaching
variable. `mag` is close to symmetric (skew ≈ -0.24) — a useful contrast
variable in the same dataset, no second dataset needed to show both
shapes.

| Column | Notes |
|---|---|
| `time` | ISO timestamp of the event |
| `latitude` / `longitude` | event location |
| `depth` | km below surface; heavily right-skewed, real outliers |
| `mag` | magnitude; roughly symmetric in this slice |
| `place` | human-readable location description |
| `type` | almost always `"earthquake"` — a few other event types possible |

(22 columns total — the rest are technical/network metadata not needed
for any Module 2 demo; only `mag`, `depth`, `place`, `time`, `latitude`,
`longitude` are expected to actually appear in lecture code.)

## `bechdel_movies.csv` — FiveThirtyEight Bechdel test and box office data

**1,794 rows, 15 columns.** One row per film (1970-2013): its Bechdel test
result (`binary` PASS/FAIL, `clean_test` reason code, raw `test`), budget,
domestic and worldwide gross, and the same three money columns adjusted to
2013 dollars (`budget_2013$`, `domgross_2013$`, `intgross_2013$`). Used only
by Day 13's lab-shaped LiveLab, `livelabs/solo-pattern-mining-rep/`, which
needs a dataset Fellows have never seen (Objective 5).

**Source**: FiveThirtyEight, data behind "The Dollar-And-Cents Case Against
Hollywood's Exclusion of Women" (Walt Hickey, 2014).
- Folder: https://github.com/fivethirtyeight/data/tree/master/bechdel
- Downloaded from:
  `https://raw.githubusercontent.com/fivethirtyeight/data/master/bechdel/movies.csv`
- Retrieved: 2026-11-17. Last upstream change to the file: commit
  `6d880e9` (2022-12-16). SHA-256 of the saved file:
  `69310a39f8b318450d48cd08a7060de37a5185ca1870ce4194418e2092d392c4`.

**License**: Creative Commons Attribution 4.0 International (CC BY 4.0).
Verified from the source itself on 2026-11-17: the repo README says "Unless
otherwise noted, our data sets are available under the Creative Commons
Attribution 4.0 International License", the repo's `LICENSE` file is the CC
BY 4.0 text, and GitHub reports the repo license as `CC-BY-4.0`. The
`bechdel/` README adds no other terms. **Attribution required**: credit
FiveThirtyEight wherever the data appears (the lab worksheet does). Per the
story, test results come from BechdelTest.com and money figures from
The-Numbers.com.

**No subsetting, no edits**: `movies.csv` saved as-is and renamed
`bechdel_movies.csv`. Real messiness, exactly as published: missing values
in `domgross` (17), `domgross_2013$` (18), `intgross`/`intgross_2013$` (11)
and `period code`/`decade code` (179, every film before 1990); 26 repeated
titles that are real remakes (distinct `imdb` ids, no duplicate rows); one
`domgross` of 0; 23 titles containing a raw HTML `&amp;`.

**Real, verified skew** (pandas 3.1.1): `intgross_2013$` skew 3.71 (mean
197.8M vs median 96.2M), `domgross_2013$` 3.96, `budget_2013$` 1.74.

| Column | Notes |
|---|---|
| `year` | release year, 1970-2013 |
| `imdb` / `title` | IMDb id (unique) / title (not unique: remakes) |
| `test` / `clean_test` / `binary` | raw result, reason code (`ok`, `dubious`, `men`, `notalk`, `nowomen`), PASS/FAIL |
| `budget`, `domgross`, `intgross` | nominal US dollars |
| `budget_2013$`, `domgross_2013$`, `intgross_2013$` | the same, in 2013 dollars |
| `code`, `period code`, `decade code` | FiveThirtyEight's grouping helpers |
