# subway-audit: where could New York add subway or rail capacity?

A screen built only on public data (no MTA API key). Full write-up: [REPORT.md](REPORT.md).

## Read these caveats first
- **Observational, not causal.** The Manhattan vs outer-borough "A/B test" is a comparison of two existing groups. Nothing was randomized.
- **One month of origin-destination data** (October 2025, Tuesday to Thursday, top 20,000 directional pairs).
- **A screening model, not an engineering study.** Bus-to-rail rankings are judgment calls. Street width, curves, utilities and stop spacing were not assessed.
- **Travel times miss out-of-system walking transfers.** Some Lower Manhattan complexes map poorly; treat those rows as low confidence.
- **Housing numbers are initial permit filings, not completions.** Amendments are excluded to avoid double counting.
- Population is borough level only. Bus demand and fare policy are not modeled.

## Headline results
- **No detectable ridership difference** between Manhattan (n=120) and outer-borough (n=273) stations. 2024-25 growth: 7.0% vs 7.7% (95% bootstrap interval on the difference -2.1 to +0.8 points, Welch p=0.37, Mann-Whitney p=0.50, Cohen's d -0.09). Recovery vs 2019: 72.8% vs 72.5% (p=0.82).
- **New-building units filed 2022-25 per 1,000 residents (2020):** 8.2 in Manhattan, 14.5 across the outer boroughs. This is a descriptive rate; the significance tests above apply to ridership, not to filings.
- **Bus corridor screen:** Flushing-Jamaica ranked first (five overlapping routes, about 57K boardings a day in October 2025, no direct subway link).
- **Short but slow trips:** for example Flushing to Forest Hills, 2.7 miles straight-line, about 25 minutes with a transfer in the travel-time model.

## What you can reproduce from this repo
| Piece | Status |
|---|---|
| Ridership comparison (`scripts/ab_test_manhattan_vs_outer.py`) | Runs from the committed CSVs |
| Station ridership parsing (`scripts/parse_station_ridership.py`) | Partial. Needs the MTA workbook and has a hard-coded local path. The scoring step behind `opportunity_score` is not included |
| OD pairs and GTFS Dijkstra travel-time model (`scripts/browser_od_gtfs_analysis.js`) | Outline only: the OD query plus a description of the later steps. The executed code is not included |
| Bus route table, permit filings | Committed as CSVs; pull scripts not included |

```
pip install numpy pandas scipy
python scripts/ab_test_manhattan_vs_outer.py
```
Run from the repo root. It rewrites `data/ab_test_results.json`.

## Data sources
MTA 2025 Subway Tables workbook, MTA Subway Origin-Destination Ridership Estimate (data.ny.gov `y2qv-fytt`), MTA static GTFS, MTA Bus Hourly Ridership (`gxb3-akrn`), NYC DOB NOW job filings (`w9ak-ipjd`). Full list in the report.
