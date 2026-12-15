import math

import pytest

from flightlog.parser import TIME_COL, Log
from flightlog.stats import motor_stats


def _log(vals):
    return Log({TIME_COL: list(range(len(vals))), "motor[0]": vals})


def test_saturation_percentage_default_scale():
    (m,) = motor_stats(_log([0.0, 2047.0, 2047.0, 1000.0]))
    assert m.saturated_pct == pytest.approx(50.0)
    assert m.minimum == 0.0
    assert m.maximum == 2047.0


def test_custom_motor_max():
    (m,) = motor_stats(_log([990.0, 900.0]), motor_max=1000.0)
    assert m.saturated_pct == pytest.approx(50.0)


def test_nan_samples_are_ignored():
    (m,) = motor_stats(_log([math.nan, 100.0, 300.0]))
    assert m.mean == pytest.approx(200.0)
    assert m.saturated_pct == 0.0


def test_all_nan_motor_is_skipped():
    assert motor_stats(_log([math.nan, math.nan])) == []


def test_no_motor_columns():
    assert motor_stats(Log({TIME_COL: [0.0, 1.0]})) == []
