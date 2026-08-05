"""Rebuild the paper's 385-series intermittent M5 panel from the official M5 data.

Usage:
    python extract_m5_subset.py --sales /path/to/sales_train_evaluation.csv --out m5_subset_385.csv

Inputs:
    sales_train_evaluation.csv  Official M5 Accuracy file (Kaggle), 30,490 rows,
                                columns: id, item_id, dept_id, cat_id, store_id,
                                state_id, d_1 ... d_1941.
    series_ids_385.csv          Shipped alongside this script; columns:
                                item_id, store_id, stratum, in_analysis.

Output:
    Long-format CSV with columns item_id, store_id, stratum, in_analysis,
    day (1..1941), units_sold. 385 series x 1,941 days = 747,285 rows.
"""

import argparse
import os
import sys

import pandas as pd

N_DAYS = 1941
N_SERIES = 385


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--sales", required=True,
                        help="Path to the official sales_train_evaluation.csv")
    parser.add_argument("--ids", default=os.path.join(os.path.dirname(os.path.abspath(__file__)),
                                                      "series_ids_385.csv"),
                        help="Path to series_ids_385.csv (default: next to this script)")
    parser.add_argument("--out", default="m5_subset_385.csv",
                        help="Output CSV path (default: m5_subset_385.csv)")
    args = parser.parse_args()

    ids = pd.read_csv(args.ids)
    required_cols = {"item_id", "store_id", "stratum", "in_analysis"}
    if not required_cols.issubset(ids.columns):
        sys.exit(f"ERROR: {args.ids} must contain columns {sorted(required_cols)}; "
                 f"found {list(ids.columns)}")
    if len(ids) != N_SERIES:
        sys.exit(f"ERROR: expected {N_SERIES} rows in {args.ids}, found {len(ids)}")

    print(f"Loaded {len(ids)} series identifiers "
          f"({int(ids['in_analysis'].sum())} in the analysis set).")

    day_cols = [f"d_{i}" for i in range(1, N_DAYS + 1)]
    sales = pd.read_csv(args.sales,
                        usecols=["item_id", "store_id"] + day_cols)
    print(f"Loaded official sales file: {len(sales)} series.")

    merged = ids.merge(sales, on=["item_id", "store_id"], how="left", validate="one_to_one")
    missing = merged[merged[day_cols[0]].isna()]
    if len(missing) > 0:
        sys.exit("ERROR: the following sampled series were not found in the sales file "
                 "(check that you are using sales_train_evaluation.csv, not the "
                 "validation file):\n" + missing[["item_id", "store_id"]].to_string(index=False))

    long_df = merged.melt(id_vars=["item_id", "store_id", "stratum", "in_analysis"],
                          value_vars=day_cols,
                          var_name="day", value_name="units_sold")
    long_df["day"] = long_df["day"].str.removeprefix("d_").astype(int)
    long_df["units_sold"] = long_df["units_sold"].astype(int)
    long_df = long_df.sort_values(["item_id", "store_id", "day"]).reset_index(drop=True)

    expected_rows = N_SERIES * N_DAYS
    if len(long_df) != expected_rows:
        sys.exit(f"ERROR: expected {expected_rows} rows after reshaping, got {len(long_df)}")

    long_df.to_csv(args.out, index=False)
    print(f"Wrote {len(long_df)} rows to {args.out}.")
    print("Filter in_analysis == 1 to obtain the 384-series analysis panel of the paper.")


if __name__ == "__main__":
    main()
