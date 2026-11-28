"""Analytics engine for Inflation Monitor.

AI-assisted economics and econometrics tooling.
Copyright (c) 2026 S M Nazmuz Sakib <sakibpedia@gmail.com>
SPDX-License-Identifier: MIT
"""

from __future__ import annotations

import math
import statistics
from typing import Any


def analyze(data: dict[str, Any]) -> dict[str, Any]:
    """Analyse the supplied economic data and return structured results."""
    cpi = [float(v) for v in data["cpi"]]
    if len(cpi) < 2:
        raise ValueError("at least two CPI observations are required")
    rates = [(cpi[i] / cpi[i - 1] - 1) * 100 for i in range(1, len(cpi))]
    gap = [float(v) for v in data.get("output_gap", [0] * len(rates))]
    n = min(len(rates), len(gap))
    if n:
        mx = statistics.fmean(gap[:n]); my = statistics.fmean(rates[:n])
        den = sum((g - mx) ** 2 for g in gap[:n])
        phillips = sum((g - mx) * (r - my) for g, r in zip(gap[:n], rates[:n])) / den if den else 0.0
    else:
        phillips = 0.0
    return {"latest_inflation_pct": round(rates[-1], 3), "average_inflation_pct": round(statistics.fmean(rates), 3),
            "volatility": round(statistics.pstdev(rates), 3), "phillips_slope": round(phillips, 4)}


def ai_insight(result: dict[str, Any]) -> str:
    """Return a plain-language interpretation of the analysis."""
    return (f"AI analyst: latest inflation is {result['latest_inflation_pct']}% with "
            f"volatility {result['volatility']}; the Phillips slope is {result['phillips_slope']}.")
