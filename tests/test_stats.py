import pytest

from flightlog.parser import load_csv
from flightlog.stats import motor_imbalance, motor_stats


def test_motor_stats_values(make_csv, sample_rows):
    stats = motor_stats(load_csv(make_csv(sample_rows)))
    assert [s.name for s in stats] == ["motor[0]", "motor[1]", "motor[2]", "motor[3]"]
    assert stats[0].minimum == 500
    assert stats[0].maximum == 599
    assert stats[0].mean == pytest.approx(549.5)
    assert stats[0].saturated_pct == 0.0


def test_saturation_detected(make_csv):
    header = ["time (us)", "motor[0]"]
    rows = [[i * 1000, 2047 if i < 25 else 1000] for i in range(100)]
    stats = motor_stats(load_csv(make_csv(rows, header)))
    assert stats[0].saturated_pct == pytest.approx(25.0)


def test_imbalance(make_csv, sample_rows):
    stats = motor_stats(load_csv(make_csv(sample_rows)))
    assert motor_imbalance(stats) == pytest.approx(60.0)


def test_no_motor_columns(make_csv):
    stats = motor_stats(load_csv(make_csv([[0], [1000]], ["time (us)"])))
    assert stats == []
    assert motor_imbalance(stats) == 0.0
