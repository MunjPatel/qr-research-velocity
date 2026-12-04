"""Three pre-registered cross-sectional hypotheses."""

from __future__ import annotations

import pandas as pd

from config import SECTOR


def build_signal_panel(prices: pd.DataFrame) -> pd.DataFrame:
    """
    Each signal is known at close of date t and predicts ret at t+1
    (except overnight→intraday which is same-day after open).
    """
    df = prices.copy()
    df["sector"] = df["symbol"].map(SECTOR).fillna("other")

    # H1: short-term reversal — high yesterday return → low next-day return
    # score = -ret_t  (long high score = long losers)
    df["sig_reversal"] = -df["ret"]

    # H2: volume shock — unusual volume predicts continuation next day
    vol_ma = df.groupby("symbol")["volume"].transform(
        lambda s: s.rolling(21, min_periods=10).mean()
    )
    df["vol_shock"] = df["volume"] / vol_ma - 1.0
    df["sig_volume"] = df["vol_shock"]

    # H3: sector-relative momentum — 21d return minus sector median
    df["ret_21"] = df.groupby("symbol")["close"].pct_change(21)
    sec_med = df.groupby(["date", "sector"])["ret_21"].transform("median")
    df["sig_sector_rs"] = df["ret_21"] - sec_med

    # Labels
    df["ret_next"] = df.groupby("symbol")["ret"].shift(-1)
    # Same-session: overnight known at open → predict intraday (tradable open→close)
    df["ret_intraday"] = df["intraday"]

    keep = [
        "date",
        "symbol",
        "sector",
        "sig_reversal",
        "sig_volume",
        "sig_sector_rs",
        "ret_next",
        "overnight",
        "ret_intraday",
    ]
    out = df[keep].dropna(subset=["sig_reversal", "sig_volume", "sig_sector_rs", "ret_next"])
    # Need enough names per day
    n = out.groupby("date")["symbol"].transform("count")
    return out.loc[n >= 40].sort_values(["date", "symbol"]).reset_index(drop=True)


HYPOTHESES = {
    "reversal_1d": {
        "signal": "sig_reversal",
        "label": "ret_next",
        "description": "1-day cross-sectional reversal (long losers / short winners)",
    },
    "volume_shock": {
        "signal": "sig_volume",
        "label": "ret_next",
        "description": "Abnormal volume continuation into next day",
    },
    "sector_rel_mom": {
        "signal": "sig_sector_rs",
        "label": "ret_next",
        "description": "21d momentum relative to sector median",
    },
}
