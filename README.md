# Research Velocity Pack — Keep/Kill Hypotheses

Three simple cross-sectional hypotheses on one Databento mega-cap panel, one OOS protocol, and a pre-registered KEEP rule. Designed to show research velocity — not a single polished winner.

## Quick start

```bash
pip install -r requirements.txt
python scripts/run_mvp.py
streamlit run app/dashboard.py
pytest tests -q
```

## Live demo

[https://keep-kill-scoreboard.streamlit.app/](https://keep-kill-scoreboard.streamlit.app/)
Uses the shared Databento price cache when present; otherwise place `prices.parquet` under `data/cache/`. Read `outputs/RESEARCH_MEMO.md` for the scoreboard (all three killed in the published run).

## Sources

- Jegadeesh / Lehmann (reversal); Gervais–Kaniel–Mingelgrin (volume); Moskowitz–Grinblatt (industry momentum)
