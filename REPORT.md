# NYC subway expansion opportunities: demand, growth and development

Prepared 1 December 2026. This report combines MTA ridership, MTA origin-destination (OD) estimates, the MTA's static GTFS schedule, and public population, jobs and permit data.

## Summary

1. **Ridership is about 73% of 2019** (4.0M average weekday vs 5.5M). Bronx stations are lowest at 64%. Manhattan, Brooklyn and Queens sit at 72-77%.
2. **Population is flat, not growing.** The city is 2.5% below its 2020 Census count. The case for new lines rests on where jobs and housing are being added, not on headcount.
3. **Midtown dominates the busiest OD pairs**, with Grand Central at one end of nearly every one. Outside Manhattan the busiest flows run along the 7 line in Queens (Flushing, Junction Blvd, 111 St, Jackson Heights).
4. **The clearest existing gaps are short trips that need a transfer.** Flushing to Forest Hills, Rego Park, Kew Gardens and Woodhaven is 2.6-3.1 miles in a straight line but takes 24-29 minutes with a transfer. Crown Heights-Utica to Flatbush Av-Brooklyn College is 2.6 miles and 24 minutes with a transfer.
5. **A/B test: Manhattan and outer-borough stations behave the same.** Ridership growth and recovery are statistically indistinguishable. Outer boroughs account for about 88% of new-building units filed since 2022 (7.4 times Manhattan), or 14.5 vs 8.2 units per 1,000 residents.
6. **Bus conversion:** the best candidate is Flushing-Jamaica, where five overlapping bus routes carry about 57K boardings a day with no direct subway link. Utica Ave is second.
7. **Top unplanned opportunities:** Utica Ave, Queens 7 line capacity and a Flushing-Queens Blvd link, and Lexington relief west of 125th St.

## Data and method

| Source | Used for |
|---|---|
| MTA 2025 Subway Tables workbook (`2025_Subway_Tables.xlsx`) | Station ridership 2019-2025, closures |
| MTA Subway OD Ridership Estimate: 2025 (data.ny.gov `y2qv-fytt`) | Station-pair flows, October 2025, Tue-Thu |
| MTA static subway GTFS (`gtfs_subway.zip`) | Midday weekday train times, 10:00-15:00 |
| NYC DOB NOW job filings (data.cityofnewyork.us `w9ak-ipjd`) | New-building filings by borough, 2022-2025 |
| NYC DCP population estimates (Vintage 2025), NYC Comptroller, NYS DOL | Population and jobs trends |

**Station ranking.** Scored on volume and 2024-25 growth. Stations with 2023-25 closures or a 2019 rebuild are flagged and left unscored (see `data/station_opportunity_ranking_2025.csv`).

**OD pairs.** Top 20,000 directional pairs, averaged to a weekday. Both directions are combined per pair.

**Close but subway-far.** For each pair I built a route-layer graph from GTFS (a node per complex and route), with a 3-minute boarding wait and a 4-minute transfer. Each GTFS station was mapped to the nearest OD complex within 0.4 miles. Excess time is the subway time minus a baseline of 3 + 4 min per mile (about 15 mph door to door). Pairs kept are 0.8-4 miles apart with at least 150 weekday trips.

**A/B test.** Group A is Manhattan stations (n=120). Group B is outer-borough stations (n=273). Outcomes are 2024-25 ridership growth and 2025 ridership as a share of 2019. Closure-distorted stations are excluded. Tests are Welch t, Mann-Whitney U and a bootstrap 95% interval on the mean difference.

## Findings

### 1. Station demand

- Fastest real growth (closure-distorted stations removed): 50 St (1) +18%, 63 St-Lexington +19%, 57 St (M) +25%, 3 Av-149 St +16%, Utica Av (A,C) +23%, WTC Cortlandt +16%.
- Lowest recovery for stations above 3,000 riders: Bronx B/D stations (Fordham Rd, Norwood-205 St, Kingsbridge Rd) at 51-54%, and 5 Av-53 St at 53%.
- Line level: the L is at 88% of 2019 and grew 13%. The M grew 11%.

### 2. Busiest OD pairs (average weekday, one way)

Grand Central to Fulton St is the top pair at about 7.8K each way. Grand Central to Union Sq (~5.2K), Times Sq (~4.9K), Hudson Yards (~3.5K) and Penn Station (~3.1K) follow. Outside Manhattan, the Flushing pairs lead: Junction Blvd (~4.7K both directions), 111 St (~3.7K) and Jackson Heights (~3.5K). These are short trips between neighboring 7 line stations, so the 7 acts as Queens' local spine.

### 3. Close but subway-far (see `data/close_but_slow_pairs.csv`)

| Pair | Straight line | Subway | Transfers | Weekday trips |
|---|---|---|---|---|
| Flushing - Forest Hills-71 Av | 2.7 mi | 25 min | 1 | ~630 |
| Flushing - Woodhaven Blvd | 2.7 mi | 24 min | 1 | ~700 |
| Flushing - Rego Park | 2.6 mi | 26 min | 1 | ~555 |
| Kew Gardens - Flushing | 3.1 mi | 29 min | 1 | ~430 |
| Crown Hts-Utica - Flatbush Av-Brooklyn College | 2.6 mi | 24 min | 1 | ~375 |
| Greenpoint Av - Atlantic Av | 3.5 mi | 34 min | 2 | ~170 |
| Nassau Av - Atlantic Av | 3.1 mi | 32 min | 2 | ~200 |
| Jackson Heights - 86 St (Manhattan) | 3.8 mi | 27 min | 1 | ~730 |
| Grand Central - Greenpoint Av | 1.9 mi | 19 min | 1 | ~620 |

Three patterns stand out. First, trips between the 7 line and Queens Blvd (E/F/M/R) all need a transfer (most likely at Jackson Heights). Second, the Utica corridor has a clear transfer penalty between the 3/4 and 2/5 in Central Brooklyn. Third, Greenpoint (G line) trips to Atlantic and Lower Manhattan take two transfers or a long detour. The volumes per pair are modest (170-800 a day), so these are targeted gaps, not blockbuster corridors.

### 4. Growth trends

- Population: 8,584,629 in July 2025, down 12,196 in a year and 219,561 (2.5%) since 2020. Net domestic migration is -113,700, offset by international inflows (+65,800) and births over deaths (+36,100).
- Since 2020 the Bronx is down 4.5%, Brooklyn 3.0%, Queens 2.0% and Manhattan 1.7%. Staten Island is up 1.1%.
- Jobs: NYC added 0.8% in 2025 (about 2,700 a month, per the Comptroller). In the year to May 2026 the region added 55,800 jobs, 37,800 of them in private education and health.
- Housing: production rose 23% in the first 10 months after City of Yes. Five neighborhood plans add about 50,000 homes over 15 years, including OneLIC (14,700 homes, 14,400 jobs), Midtown South (9,700) and Atlantic Avenue (4,600 homes, 2,800 jobs).

### 5. Projects already moving

Second Ave Subway Phase 2 (under construction, $7.7B), the Interborough Express (design, draft environmental review due Q4 2026, at least five years to open) and Penn Station Access (four Bronx Metro-North stations, 2027). These are not open opportunities, so they are ranked below the unplanned ones.

### 6. A/B test: Manhattan vs outer-borough development

**Ridership outcomes (station level, closure-distorted stations excluded)**

| Outcome | Manhattan | Outer boroughs | Difference | 95% interval | Welch p | Mann-Whitney p |
|---|---|---|---|---|---|---|
| Growth 2024-25 (mean) | 7.0% | 7.7% | -0.7 pp | -2.1 to +0.8 | 0.37 | 0.50 |
| Recovery vs 2019 (mean) | 72.8% | 72.5% | +0.3 pp | -2.1 to +2.7 | 0.82 | 0.56 |
| Growth (ridership-weighted) | 6.7% | 7.1% | | | | |
| Recovery (ridership-weighted) | 73.1% | 75.3% | | | | |

The effect sizes are tiny (Cohen's d of -0.09 and +0.02). There is no detectable difference.

**Development (DOB NOW new-building initial filings, 2022-2025)**

| Borough | Units filed | Units per 1,000 residents (2020) |
|---|---|---|
| Manhattan | 13,832 | 8.2 |
| Brooklyn | 39,980 | 14.6 |
| Bronx | 29,435 | 20.0 |
| Queens | 29,483 | 12.3 |
| Staten Island | 3,850 | 7.8 |
| **Outer boroughs combined** | **102,748** | **14.5** |

In 2025 alone Manhattan filed 4,344 units against 38,038 in the outer boroughs, about 10% of the total.

**Reading it.** Outer boroughs are absorbing most of the new housing, and per resident they are building about 1.8 times as much as Manhattan. Yet their stations aren't growing faster or recovering more. The Bronx is the clearest case: highest filings per resident (20.0) and the highest station growth (11.8% weighted), but the lowest recovery (64%). Across the four boroughs with subway service, the rank correlation between filings per resident and ridership growth is 0.8, but with n=4 it means nothing statistically.

**This is an observational comparison, not a randomized experiment.** Filings are proposals, not completions. New buildings take years to fill, so 2022-25 filings can't yet show up in 2025 ridership. Office recovery in Manhattan, remote work and fare policy all differ between the groups.

## Revised corridor ranking

| # | Corridor | Status | Evidence |
|---|---|---|---|
| 1 | Utica Ave extension | Unfunded, stale study | Atlantic Ave rezoning, Utica Av (A,C) +23% at 67% recovery, B46 bus about 44K daily riders, Crown Hts-Utica to Flatbush transfer gap |
| 2 | Queens 7 line capacity / Flushing-Queens Blvd link | No plan | Flushing 45K riders, OneLIC adds 14,700 homes and 14,400 jobs, transfer gap to Queens Blvd |
| 3 | Lexington relief west of 125th St | Unfunded | Builds on Phase 2, which is moving |
| 4 | West Side and Hudson Yards | No plan | Hudson Yards at 113% of 2019 |
| 5 | Southeast Queens / Jamaica | Jamaica rezoning passed | Low recovery at Jamaica terminals, feeder need |
| 6 | L/M crosstown capacity | Service fix | L +13%, M +11% |
| 7 | Interborough Express | In design | Already moving |
| 8 | Bronx access | Penn Access 2027 | Weak demand, new service arriving |

## Bus routes that could become rail or light rail

**Method.** Boardings by route for October 2025 come from the MTA Bus Hourly Ridership dataset (data.ny.gov `gxb3-akrn`). Local and Select Bus Service (SBS) variants are combined, and daily figures are monthly boardings divided by 31 (`data/bus_routes_oct2025_top40.csv`). The screen is my judgment, not an engineering study. It weighs demand, the subway ridership at each end of the corridor, whether a right-of-way or prior study exists, and cost realism. I did not assess street width, curves, utilities or stop spacing.

**What the numbers say.** The MTA's 2025 annual top 10 is M15 (11.96M), Q58 (6.23M), Bx12 (6.01M), B6 (5.73M), B46 (5.46M), B82 (5.38M), M14A/D (5.22M), B44 (5.10M), Q27 (4.89M) and Q44 (4.83M). In October 2025 only the M15 exceeded 20,000 boardings a day (about 33,400). Every other route was at 16,000 or below. So rail-scale demand has to come from corridors where several routes overlap, not from any single route. Routes also changed in 2025 with the Queens Bus Network Redesign, so Queens numbers don't compare cleanly with earlier years.

**Check on older figures.** The MTA's Utica study cites about 44,000 daily B46 riders. October 2025 shows about 13,600 a day, roughly a third of that. The older number likely predates the pandemic and the bus-network changes, so the demand case for Utica should use current counts.

| Rank | Corridor | Routes (Oct 2025 boardings per day) | Anchors and existing groundwork | Screening call |
|---|---|---|---|---|
| 1 | **Flushing-Jamaica** | Q25 (16.0K), Q44 (14.2K), Q17 (10.0K), Q20 (8.6K), Q65 (8.5K): about 57K combined, with overlap likely | Flushing-Main St (45K weekday entries) and Jamaica Center (22K) at the ends, with no direct subway between them. The city's bus plan already lists Kissena Blvd/Union St/Parsons Blvd and the Bronx-Flushing-Jamaica corridor | **Best candidate.** Strong demand, link missing in the rail network. Light rail or BRT. Verify the five routes against route shapes first. |
| 2 | **Utica Ave** | B46 (13.6K) | MTA's study evaluated BRT or light rail for B46, and the Utica Av station was reportedly built with room for an extension. The MTA scored a subway extension middling on cost and gave BRT higher marks. Anchors: Crown Hts-Utica (17K), Utica Av A/C (10.8K) | **Strong.** BRT first, rail later if demand holds. |
| 3 | **Nostrand / Flatbush Ave** | B44 (12.7K), B41 (10.6K): about 23K combined | Ends at Flatbush Av-Brooklyn College (13K entries, 66% of 2019). A Nostrand extension has been floated and dropped | **Medium.** Subway-scale cost for 23K a day. |
| 4 | **Woodhaven / Cross Bay Blvd** | Q53 (7.3K) | The abandoned Rockaway Beach Branch right-of-way is on the MTA's list of expansion projects | **Medium.** Rail on an existing right-of-way is feasible, but demand is modest. |
| 5 | **Fordham Rd / Pelham Pkwy** | Bx12 (12.4K) | Bx12 had 6.0M riders in 2025 against 13.0M in 2019. The city advanced its first Bronx busway in July 2026 | **Low.** Demand has fallen and a busway is already moving. |
| 6 | **Second Ave / M15** | M15 (33.4K) | The Second Ave Subway already parallels it in the Upper East Side. Phase 3 ranked 9th of 25 in the MTA's comparative evaluation | **Not a conversion.** This is a case for finishing the subway. |
| 7 | **Manhattan crosstowns** | M86 (12.6K), M96 (9.0K), M79 (7.6K), M23, M42 | No plan | **Low.** Real demand, but the cost would be subway-scale. |
| 8 | **Staten Island North Shore** | Not pulled | An abandoned right-of-way exists, but the MTA chose BRT over light rail ($350M+) | **Low** for rail. |

**What this adds to the main ranking.** Flushing-Jamaica did not appear in the earlier station or OD work, because the pairs were small. The bus data shows why: demand is spread across five overlapping routes, with nothing rail-based to capture it. It belongs alongside Utica Ave near the top of the list.

## Limitations

- **Travel-time model.** It only allows transfers inside a station complex, so out-of-system walking transfers are missed (Jamaica-179 St to Jamaica Center is probably affected). Lower Manhattan complexes mapped poorly: Prince St to WTC shows two transfers when the R/W run direct. I treat those rows as low confidence and don't base conclusions on them.
- **OD sample.** One month (October 2025), Tuesday to Thursday, top 20,000 directional pairs.
- **Boundary.** Manhattan vs outer boroughs in the pair analysis uses a hand-drawn polygon.
- **Development data.** Initial filings only. Amendments double-count units, so I excluded them. Filings are not completions.
- **Population.** Borough level only. No neighborhood-level population or jobs data.
- **Fares and buses.** Bus demand and fare policy are not modeled.

## Next steps

1. Join census-tract population and jobs to the GTFS to find housing and job growth with no rail within a 10-minute walk.
2. Add out-of-system transfers from `transfers.txt` and fix the lower Manhattan complex mapping.
3. Compare 2022-25 completions (not filings) with ridership growth at the station level.

## Sources

- [NYC DCP population estimates, March 2026](https://s-media.nyc.gov/agencies/dcp/assets/files/pdf/data-tools/population/population-estimates/new-york-city-population-estimates-and-trends-march-2026.pdf)
- [NYC Comptroller, What Is Going on with NYC Jobs? (Feb 2026)](https://comptroller.nyc.gov/reports/what-is-going-on-with-nyc-jobs)
- [NYS DOL New York City region labor market, July 2026](https://dol.ny.gov/system/files/documents/2026/07/new-york-city.pdf)
- [MTA Subway Origin-Destination Ridership Estimate: 2025](https://data.ny.gov/d/y2qv-fytt)
- [NYC DOB NOW job application filings](https://data.cityofnewyork.us/resource/w9ak-ipjd.json)
- [FTA profile, Second Avenue Subway Phase 2](https://www.transit.dot.gov/sites/fta.dot.gov/files/2024-03/NY-New-York-Second-Avenue-Subway-Phase-2-Profile-AR25.pdf)
- [Interborough Express](https://ibx.mta.info/)
- [Penn Station Access](https://mta.info/project/penn-station-access)
- [Utica Avenue Transit Improvements Study](https://www.mta.info/project/utica-avenue-transit-improvements-study)
- [MTA Bus Hourly Ridership: Beginning 2025](https://data.ny.gov/d/gxb3-akrn)
- [MTA 2025 subway and bus ridership](https://www.mta.info/agency/new-york-city-transit/ridership/2025)
- [MTA 20-Year Needs Assessment, expansion projects](https://future.mta.info/expand)
- [NYC Bus Action Plan project list](https://www.nyc.gov/html/brt/html/plan/plan.shtml)
- [Staten Island North Shore BRT](https://mta.info/project/staten-island-north-shore-bus-rapid-transit)
- [OneLIC plan approved (6sqft)](https://www.6sqft.com/14700-homes-long-island-city-rezoning-approved/?p=226465)
- [Atlantic Avenue plan approved](https://www.nyc.gov/mayors-office/news/2025/05/mayor-adams-celebrates-city-council-approval-administration-s-plan-create-4-600-new-homes)
- [City of Yes first-year housing production (6sqft)](https://www.6sqft.com/?p=228212)
