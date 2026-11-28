"""Tests for Inflation Monitor.

Copyright (c) 2026 S M Nazmuz Sakib <sakibpedia@gmail.com>
SPDX-License-Identifier: MIT
"""

from inflation_monitor.core import ai_insight, analyze

SAMPLE = {'cpi': [100, 101.5, 103, 104.2], 'output_gap': [-1, 0, 1, 1.5]}


def test_analyze_returns_a_dictionary():
    result = analyze(SAMPLE)
    assert isinstance(result, dict)
    assert result


def test_insight_is_readable():
    result = analyze(SAMPLE)
    insight = ai_insight(result)
    assert "AI analyst" in insight
    assert len(insight) > 20
