from __future__ import annotations

from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DATA_CACHE = ROOT / "data" / "cache"
OUTPUTS = ROOT / "outputs"

OOS_START = "2025-01-01"
COST_BPS = 10.0
TOP_FRAC = 0.20

# Kill rule (pre-registered): OOS net Sharpe < 0.25 OR |t| < 1.0 → kill
SHARPE_KEEP = 0.25
T_KEEP = 1.0

# Sector map for relative-strength hypothesis (coarse GICS-like buckets)
SECTOR: dict[str, str] = {
    "AAPL": "tech", "MSFT": "tech", "GOOG": "tech", "GOOGL": "tech", "META": "tech",
    "NVDA": "tech", "AVGO": "tech", "ORCL": "tech", "CRM": "tech", "ADBE": "tech",
    "CSCO": "tech", "INTC": "tech", "AMD": "tech", "QCOM": "tech", "TXN": "tech",
    "IBM": "tech", "INTU": "tech", "AMZN": "consumer", "TSLA": "consumer", "HD": "consumer",
    "LOW": "consumer", "MCD": "consumer", "SBUX": "consumer", "NKE": "consumer",
    "TGT": "consumer", "COST": "consumer", "WMT": "consumer", "PG": "consumer",
    "KO": "consumer", "PEP": "consumer", "PM": "consumer", "MO": "consumer",
    "MDLZ": "consumer", "JPM": "financials", "BAC": "financials", "WFC": "financials",
    "C": "financials", "GS": "financials", "MS": "financials", "BLK": "financials",
    "AXP": "financials", "V": "financials", "MA": "financials", "SCHW": "financials",
    "USB": "financials", "BK": "financials", "COF": "financials", "MET": "financials",
    "AIG": "financials", "JNJ": "health", "UNH": "health", "LLY": "health", "ABBV": "health",
    "MRK": "health", "PFE": "health", "ABT": "health", "TMO": "health", "DHR": "health",
    "BMY": "health", "AMGN": "health", "GILD": "health", "MDT": "health", "ISRG": "health",
    "CVS": "health", "XOM": "energy", "CVX": "energy", "COP": "energy", "BA": "industrial",
    "CAT": "industrial", "GE": "industrial", "HON": "industrial", "UNP": "industrial",
    "UPS": "industrial", "FDX": "industrial", "LMT": "industrial", "RTX": "industrial",
    "GD": "industrial", "DE": "industrial", "EMR": "industrial", "MMM": "industrial",
    "DOW": "materials", "LIN": "materials", "NEE": "utilities", "DUK": "utilities",
    "SO": "utilities", "AMT": "reit", "SPG": "reit", "DIS": "comms", "NFLX": "comms",
    "CMCSA": "comms", "CHTR": "comms", "T": "comms", "VZ": "comms", "TMUS": "comms",
    "PYPL": "tech", "BKNG": "consumer", "GM": "consumer", "F": "consumer",
}
