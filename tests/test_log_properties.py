import pytest

from flightlog.parser import TIME_COL, Log


def test_empty_log():
    log = Log()
    assert len(log) == 0
    assert log.duration_s == 0.0
    assert log.sample_rate_hz == 0.0


def test_single_sample_has_no_duration():
    log = Log({TIME_COL: [500.0]})
    assert len(log) == 1
    assert log.duration_s == 0.0
    assert log.sample_rate_hz == 0.0


def test_duration_and_rate():
    log = Log({TIME_COL: [0.0, 1000.0, 2000.0]})
    assert log.duration_s == pytest.approx(0.002)
    assert log.sample_rate_hz == pytest.approx(1000.0)


def test_columns_filters_by_prefix():
    log = Log({TIME_COL: [0.0], "motor[0]": [1.0], "motor[1]": [2.0], "gyroADC[0]": [3.0]})
    assert log.columns("motor[") == ["motor[0]", "motor[1]"]
    assert log.columns("nothing") == []
