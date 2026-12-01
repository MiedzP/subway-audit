"""A/B comparison: Manhattan stations (A) vs outer-borough stations (B).

Inputs
  data/station_opportunity_ranking_2025.csv  (from the MTA 2025 subway ridership workbook)
  data/dob_new_building_filings.csv          (NYC DOB NOW "New Building" initial filings only, job_filing_number ending -I1, 2022-2025; amendments excluded because they double-count units)

Outcomes (station level)
  growth_24_25      2025 avg weekday ridership / 2024 - 1
  recovery_vs_2019  2025 avg weekday ridership / 2019

Stations flagged as closure-distorted (2023-25 closures or a 2019 rebuild) are excluded.
This is an observational comparison, not a randomized experiment.
"""
import json
import numpy as np
import pandas as pd
from scipy import stats

rng = np.random.default_rng(42)
st = pd.read_csv("data/station_opportunity_ranking_2025.csv")
st = st[st.data_flag.isna() & (st.y2019 > 0) & (st.y2024 > 0)].copy()
st["group"] = np.where(st.boro == "M", "A_Manhattan", "B_Outer")

def boot_diff(a, b, w_a=None, w_b=None, n=10000):
    out = []
    for _ in range(n):
        ia = rng.integers(0, len(a), len(a)); ib = rng.integers(0, len(b), len(b))
        ma = np.average(a[ia], weights=None if w_a is None else w_a[ia])
        mb = np.average(b[ib], weights=None if w_b is None else w_b[ib])
        out.append(ma - mb)
    return np.percentile(out, [2.5, 97.5])

res = {}
for metric in ["growth_24_25", "recovery_vs_2019"]:
    A = st[st.group == "A_Manhattan"]; B = st[st.group == "B_Outer"]
    a, b = A[metric].values, B[metric].values
    t, p = stats.ttest_ind(a, b, equal_var=False)
    u, pu = stats.mannwhitneyu(a, b, alternative="two-sided")
    pooled = np.sqrt((a.var(ddof=1) + b.var(ddof=1)) / 2)
    wa, wb = A.avg_weekday_2025.values, B.avg_weekday_2025.values
    res[metric] = {
        "n_A": len(a), "n_B": len(b),
        "mean_A": a.mean(), "mean_B": b.mean(),
        "median_A": float(np.median(a)), "median_B": float(np.median(b)),
        "weighted_mean_A": float(np.average(a, weights=wa)),
        "weighted_mean_B": float(np.average(b, weights=wb)),
        "diff_A_minus_B": a.mean() - b.mean(),
        "boot95_diff": boot_diff(a, b).tolist(),
        "welch_t": t, "welch_p": p, "mannwhitney_p": pu,
        "cohens_d": (a.mean() - b.mean()) / pooled,
    }

dev = pd.read_csv("data/dob_new_building_filings.csv")
dev["group"] = np.where(dev.borough == "Manhattan", "A_Manhattan", "B_Outer")
dev_g = dev.groupby(["year", "group"])[["jobs", "proposed_units"]].sum().reset_index()
pop2020 = {"Manhattan": 1694251, "Brooklyn": 2736074, "Queens": 2405464, "Bronx": 1472654, "Staten Island": 495747}
dev["units_per_1000_res_2020"] = dev.apply(lambda r: 1000 * r.proposed_units / pop2020[r.borough], axis=1)

print(json.dumps(res, indent=2, default=float))
print(dev_g.to_string(index=False))
tot = dev.groupby("borough").agg(units=("proposed_units", "sum"), jobs=("jobs", "sum")).assign(
    per_1000=lambda d: [1000 * u / pop2020[b] for b, u in zip(d.index, d.units)])
print(tot.round(1).to_string())
bor = st.groupby("boro").apply(lambda d: pd.Series({
    "stations": len(d), "wavg_growth": np.average(d.growth_24_25, weights=d.avg_weekday_2025),
    "recovery": d.avg_weekday_2025.sum() / d.y2019.sum()}))
print(bor.round(3).to_string())
json.dump(res, open("data/ab_test_results.json", "w"), indent=2, default=float)
