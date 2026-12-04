from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

from research import decide  # noqa: E402


def test_keep_requires_both_thresholds():
    assert decide({"sharpe": 0.5, "t_stat": 1.5}) == "KEEP"
    assert decide({"sharpe": 0.1, "t_stat": 2.0}) == "KILL"
    assert decide({"sharpe": 1.0, "t_stat": 0.5}) == "KILL"


def test_nan_is_kill():
    assert decide({"sharpe": float("nan"), "t_stat": 2.0}) == "KILL"
