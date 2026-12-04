# Research Velocity Pack

**Role:** Quantitative Researcher  
**Sources:** Jegadeesh / Lehmann reversal; Gervais–Kaniel–Mingelgrin volume; Moskowitz–Grinblatt industry momentum; Two Sigma research-culture framing

Three hypotheses, **one** OOS protocol, pre-registered KEEP/KILL. Designed to show research velocity — not a single polished winner.

## Reproduce

```bash
cd portfolio/projects
.venv\Scripts\activate
# requires QR1 Databento cache (or place prices.parquet under data/cache)
python quantitative-researcher/13_qr_research_velocity/scripts/run_mvp.py
streamlit run quantitative-researcher/13_qr_research_velocity/app/dashboard.py
pytest quantitative-researcher/13_qr_research_velocity/tests -q
```

Read `outputs/RESEARCH_MEMO.md` first.


## GitHub / Streamlit

Repo: `https://github.com/MunjPatel/qr-research-velocity`

```bash
pip install -r requirements.txt
python scripts/run_mvp.py
streamlit run app/dashboard.py
pytest tests -q
```

Streamlit Cloud: main file `app/dashboard.py`. Dashboard reads `outputs/` artifacts
(committed for demo). Re-run MVP locally to refresh; never commit `.env`.
