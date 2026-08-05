# M5 subset — 385 stratified intermittent series

The paper's real-data panel is a stratified sample of 385 intermittent series drawn
from the 18,958 series of the SBC intermittent quadrant of the M5 competition
dataset (ADI ≥ 1.32, CV² < 0.49), after ADF stationarity and white-noise screening.
Strata are fixed-threshold bands of ADI, CV², and zero-day percentage; allocation
is proportional to stratum population (Table 2 of the manuscript). One series,
`FOODS_3_713` at store `CA_4`, is excluded post hoc by a cross-method outlier rule,
leaving the n = 384 analysis set used for all reported results.

## Files

- `series_ids_385.csv` — one row per sampled series with columns:
  - `item_id` — M5 item identifier (e.g., `FOODS_3_713`)
  - `store_id` — M5 store identifier (e.g., `CA_4`)
  - `stratum` — three-letter stratum code (ADI / CV² / zero-percentage bands;
    H = high, M = middle, L = low), as defined in Section III-A of the manuscript
  - `in_analysis` — `1` for the 384 analysis series, `0` for the single
    outlier-screened series
- `extract_m5_subset.py` — rebuilds the daily panel for these series from the
  official M5 data.

## Obtaining the raw M5 data

Download the official M5 Accuracy competition data from Kaggle:

https://www.kaggle.com/competitions/m5-forecasting-accuracy/data

Only `sales_train_evaluation.csv` (30,490 series × 1,941 days, `d_1`–`d_1941`)
is required. The M5 data are subject to the competition's terms of use and are
not redistributed in this repository.

## Rebuilding the panel

```
python extract_m5_subset.py --sales /path/to/sales_train_evaluation.csv --out m5_subset_385.csv
```

The output is a long-format CSV with columns `item_id`, `store_id`, `stratum`,
`in_analysis`, `day` (1–1941), `units_sold` — 385 × 1,941 = 747,285 rows.
Filtering to `in_analysis == 1` gives the exact 384-series analysis panel of
the manuscript.
