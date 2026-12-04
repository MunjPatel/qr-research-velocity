"""Three hypotheses · one OOS protocol · pre-registered kill rules."""

from __future__ import annotations

import json
import sys
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

from config import COST_BPS, OOS_START, OUTPUTS, SHARPE_KEEP, T_KEEP  # noqa: E402
from data import load_prices  # noqa: E402
from research import run_battery  # noqa: E402
from signals import build_signal_panel  # noqa: E402


def main() -> None:
    out = OUTPUTS
    out.mkdir(parents=True, exist_ok=True)

    print("Loading prices...")
    prices = load_prices()
    print("Building signals...")
    panel = build_signal_panel(prices)
    panel.to_parquet(out / "signal_panel.parquet", index=False)
    print(
        f"Panel: {len(panel):,} rows | {panel['symbol'].nunique()} names | "
        f"{panel['date'].min().date()} → {panel['date'].max().date()}"
    )

    print("Running hypothesis battery...")
    res = run_battery(panel)
    res["summary"].to_csv(out / "model_summary.csv", index=False)
    res["decisions"].to_csv(out / "decisions.csv", index=False)
    res["long_short"].to_csv(out / "long_short_returns.csv", index=False)

    meta = {
        "oos_start": OOS_START,
        "cost_bps": COST_BPS,
        "sharpe_keep": SHARPE_KEEP,
        "t_keep": T_KEEP,
        "n_rows": int(len(panel)),
        "n_symbols": int(panel["symbol"].nunique()),
        "n_keep": res["n_keep"],
        "n_kill": res["n_kill"],
        "date_min": str(panel["date"].min().date()),
        "date_max": str(panel["date"].max().date()),
    }
    (out / "meta.json").write_text(json.dumps(meta, indent=2), encoding="utf-8")
    pd.Series(meta).to_csv(out / "summary.csv")

    dec = res["decisions"].set_index("hypothesis")
    memo = f"""# Research Memo — Research Velocity Pack

## Hypothesis set (pre-registered)
Three simple cross-sectional ideas on the same Databento mega-cap panel, same costs, same OOS cut.
**Velocity > one polished success** — ship/kill with a written rule before looking at OOS.

| ID | Idea |
|----|------|
| reversal_1d | 1-day reversal (score = −r_t) |
| volume_shock | Abnormal volume continuation |
| sector_rel_mom | 21d return − sector median |

## Protocol
- **Data:** Databento EQUS.MINI daily (via QR1 cache), ~100 US large-caps
- **Sample:** {meta['date_min']} → {meta['date_max']}
- **OOS:** dates ≥ {OOS_START}
- **Book:** top/bottom 20% equal-weight, daily rebalance, {COST_BPS:.0f} bps one-way on turnover
- **KEEP iff** OOS net Sharpe ≥ {SHARPE_KEEP} **and** |t| ≥ {T_KEEP}; else **KILL**

## Decisions
| Hypothesis | OOS Sharpe | t-stat | Rank IC | Decision |
|------------|------------|--------|---------|----------|
"""
    for h, r in dec.iterrows():
        memo += (
            f"| {h} | {r['sharpe']:.3f} | {r['t_stat']:.2f} | {r['mean_rank_ic']:.4f} | "
            f"**{r['decision']}** |\n"
        )

    memo += f"""
## Scoreboard
- KEEP: **{meta['n_keep']}**
- KILL: **{meta['n_kill']}**

Killing two (or three) honestly is the point. A research process that only publishes winners is not a process.

## Limitations
- Mega-cap universe; signals may work differently in mid/small cap
- Daily bars only — “overnight” microstructure not fully observed
- Sector map is coarse and static
- Kill thresholds are stylized (not HLZ t≳3); raise the bar for production

## Sources
- Jegadeesh (1990) / Lehmann — short-term reversal
- Gervais–Kaniel–Mingelgrin — high-volume return premium
- Moskowitz–Grinblatt — industry momentum
- Two Sigma / HF research culture — velocity + kill criteria
"""
    (out / "RESEARCH_MEMO.md").write_text(memo, encoding="utf-8")
    print("QR3 research velocity complete →", out)
    print(res["decisions"].to_string(index=False))


if __name__ == "__main__":
    main()
