import os
import time
from datetime import datetime
from pathlib import Path

import akshare as ak
import pandas as pd

OUT_DIR = Path("za/daily_incr")
OUT_DIR.mkdir(parents=True, exist_ok=True)


def main():
    today = datetime.now().strftime("%Y%m%d")
    print(f"Fetching spot data for {today} ...")

    df = ak.stock_zh_a_spot_sina()
    if df is None or df.empty:
        print("Empty dataframe, skip.")
        return

    if len(df) < 1000:
        print(f"WARNING: only {len(df)} rows returned, check the interface.")

    path = OUT_DIR / f"{today}.csv"
    tmp = path.with_suffix(".csv.tmp")

    df.to_csv(
        tmp,
        index=False,
        encoding="utf-8-sig",
        lineterminator="\n",
    )
    os.replace(tmp, path)

    size_kb = path.stat().st_size / 1024
    print(f"Saved {path}  rows={len(df)}  cols={len(df.columns)}  size={size_kb:.1f} KB")


if __name__ == "__main__":
    main()
