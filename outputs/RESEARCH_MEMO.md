# Research Memo — Research Velocity Pack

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
- **Sample:** 2023-05-03 → 2026-11-25
- **OOS:** dates ≥ 2025-01-01
- **Book:** top/bottom 20% equal-weight, daily rebalance, 10 bps one-way on turnover
- **KEEP iff** OOS net Sharpe ≥ 0.25 **and** |t| ≥ 1.0; else **KILL**

## Decisions
| Hypothesis | OOS Sharpe | t-stat | Rank IC | Decision |
|------------|------------|--------|---------|----------|
| reversal_1d | -0.886 | -1.22 | 0.0135 | **KILL** |
| volume_shock | -1.244 | -1.71 | 0.0091 | **KILL** |
| sector_rel_mom | -0.982 | -1.35 | -0.0069 | **KILL** |

## Scoreboard
- KEEP: **0**
- KILL: **3**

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
