"""Load Databento daily bars (reuse QR1 cache when present)."""

from __future__ import annotations

from pathlib import Path

import pandas as pd

from config import DATA_CACHE, ROOT


def load_prices() -> pd.DataFrame:
    DATA_CACHE.mkdir(parents=True, exist_ok=True)
    local = DATA_CACHE / "prices.parquet"
    if local.exists():
        df = pd.read_parquet(local)
        df["date"] = pd.to_datetime(df["date"])
        return df

    qr1 = (
        ROOT.parents[0]
        / "11_qr_cross_section_gbdt"
        / "data"
        / "cache"
        / "equs_mini_ohlcv_2023-04-03_2026-11-28.parquet"
    )
    if not qr1.exists():
        raise FileNotFoundError(
            f"Missing price cache. Run QR1 download first or place parquet at {local}"
        )
    print(f"Reusing QR1 cache: {qr1}")
    raw = pd.read_parquet(qr1)
    raw["date"] = pd.to_datetime(raw["date"]).dt.tz_localize(None).dt.normalize()
    raw = raw.sort_values(["symbol", "date"]).drop_duplicates(["date", "symbol"])
    raw["ret"] = raw.groupby("symbol")["close"].pct_change()
    raw["overnight"] = raw["open"] / raw.groupby("symbol")["close"].shift(1) - 1.0
    raw["intraday"] = raw["close"] / raw["open"] - 1.0
    raw.to_parquet(local, index=False)
    return raw
