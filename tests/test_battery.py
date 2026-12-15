import math

import pytest

from flightlog.parser import TIME_COL, Log
from flightlog.stats import VBAT_COL, battery_stats


def _log(vals):
    return Log({TIME_COL: list(range(len(vals))), VBAT_COL: vals})


def test_missing_column_returns_none():
    assert battery_stats(Log({TIME_COL: [0.0, 1.0]})) is None


def test_all_nan_returns_none():
    assert battery_stats(_log([math.nan, math.nan])) is None


def test_sag_is_start_minus_minimum():
    b = battery_stats(_log([16.0, 15.0, 15.5]))
    assert (b.start_v, b.min_v, b.end_v) == (16.0, 15.0, 15.5)
    assert b.sag_v == pytest.approx(1.0)


def test_leading_nan_is_skipped():
    b = battery_stats(_log([math.nan, 16.0, 15.0]))
    assert b.start_v == 16.0
