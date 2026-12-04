"""Shared OOS protocol + pre-registered kill rules."""

from __future__ import annotations

import numpy as np
import pandas as pd

from config import COST_BPS, OOS_START, SHARPE_KEEP, T_KEEP, TOP_FRAC
from signals import HYPOTHESES


def form_long_short(
    panel: pd.DataFrame,
    signal: str,
    label: str,
    cost_bps: float = COST_BPS,
    top_frac: float = TOP_FRAC,
) -> pd.DataFrame:
    rows = []
    prev_w: dict[str, float] = {}
    for d, g in panel.groupby("date"):
        g = g.dropna(subset=[signal, label])
        n = len(g)
        if n < 20:
            continue
        k = max(2, int(n * top_frac))
        g = g.sort_values(signal)
        short = g.head(k)
        long = g.tail(k)
        weights = {s: 0.0 for s in g["symbol"]}
        for s in long["symbol"]:
            weights[s] = 1.0 / k
        for s in short["symbol"]:
            weights[s] = -1.0 / k
        gross = float(long[label].mean() - short[label].mean())
        all_s = set(weights) | set(prev_w)
        turnover = 0.5 * sum(abs(weights.get(s, 0.0) - prev_w.get(s, 0.0)) for s in all_s)
        cost = turnover * (cost_bps / 10000.0)
        rows.append(
            {
                "date": d,
                "gross": gross,
                "net": gross - cost,
                "turnover": turnover,
                "n": n,
            }
        )
        prev_w = weights
    return pd.DataFrame(rows).sort_values("date").reset_index(drop=True)


def summarize(ls: pd.DataFrame) -> dict:
    if ls.empty:
        return {
            "n_days": 0,
            "ann_mean": float("nan"),
            "sharpe": float("nan"),
            "t_stat": float("nan"),
            "avg_turnover": float("nan"),
            "hit_rate": float("nan"),
            "max_dd": float("nan"),
        }
    net = ls["net"]
    mu, sd = float(net.mean()), float(net.std(ddof=1))
    sharpe = (mu / sd) * np.sqrt(252) if sd > 0 else float("nan")
    t_stat = mu / (sd / np.sqrt(len(net))) if sd > 0 else float("nan")
    wealth = (1 + net).cumprod()
    max_dd = float((wealth / wealth.cummax() - 1).min())
    return {
        "n_days": len(ls),
        "ann_mean": mu * 252,
        "sharpe": sharpe,
        "t_stat": t_stat,
        "avg_turnover": float(ls["turnover"].mean()),
        "hit_rate": float((net > 0).mean()),
        "max_dd": max_dd,
    }


def rank_ic(panel: pd.DataFrame, signal: str, label: str) -> float:
    ics = []
    for _, g in panel.groupby("date"):
        g = g.dropna(subset=[signal, label])
        if len(g) < 10:
            continue
        ics.append(g[signal].rank().corr(g[label].rank()))
    arr = np.asarray(ics, dtype=float)
    return float(np.nanmean(arr)) if np.isfinite(arr).any() else float("nan")


def decide(oos_stats: dict) -> str:
    """Pre-registered kill rule."""
    sharpe = oos_stats.get("sharpe", float("nan"))
    t_stat = oos_stats.get("t_stat", float("nan"))
    if not np.isfinite(sharpe) or not np.isfinite(t_stat):
        return "KILL"
    if sharpe >= SHARPE_KEEP and abs(t_stat) >= T_KEEP:
        return "KEEP"
    return "KILL"


def run_battery(panel: pd.DataFrame) -> dict:
    panel = panel.copy()
    panel["date"] = pd.to_datetime(panel["date"])
    is_df = panel.loc[panel["date"] < OOS_START]
    oos_df = panel.loc[panel["date"] >= OOS_START]

    summary_rows = []
    ls_frames = []
    decisions = []

    for name, spec in HYPOTHESES.items():
        sig, lab = spec["signal"], spec["label"]
        for split, df in (("IS", is_df), ("OOS", oos_df)):
            ls = form_long_short(df, sig, lab)
            stats = summarize(ls)
            ic = rank_ic(df, sig, lab)
            row = {
                "hypothesis": name,
                "split": split,
                "description": spec["description"],
                "mean_rank_ic": ic,
                **stats,
            }
            if split == "OOS":
                decision = decide(stats)
                row["decision"] = decision
                decisions.append({"hypothesis": name, "decision": decision, **stats, "mean_rank_ic": ic})
            else:
                row["decision"] = ""
            summary_rows.append(row)
            ls = ls.copy()
            ls["hypothesis"] = name
            ls["split"] = split
            ls_frames.append(ls)

    summary = pd.DataFrame(summary_rows)
    decisions_df = pd.DataFrame(decisions)
    n_keep = int((decisions_df["decision"] == "KEEP").sum())
    n_kill = int((decisions_df["decision"] == "KILL").sum())
    return {
        "summary": summary,
        "decisions": decisions_df,
        "long_short": pd.concat(ls_frames, ignore_index=True),
        "n_keep": n_keep,
        "n_kill": n_kill,
    }
