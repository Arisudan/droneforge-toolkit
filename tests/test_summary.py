import json

import pytest

from flightlog.parser import Log, load_csv
from flightlog.stats import MotorStat, motor_imbalance, summarize


def test_imbalance_of_no_motors_is_zero():
    assert motor_imbalance([]) == 0.0


def test_imbalance_is_spread_of_means():
    stats = [MotorStat("a", 0, 100, 0, 0), MotorStat("b", 0, 130, 0, 0)]
    assert motor_imbalance(stats) == pytest.approx(30.0)


def test_summary_of_empty_log():
    s = summarize(Log())
    assert s["samples"] == 0
    assert s["motors"] == []
    assert s["gyro_noise"] == {}
    assert s["battery"] is None


def test_summary_is_json_serialisable(make_csv, sample_rows):
    s = summarize(load_csv(make_csv(sample_rows)))
    assert json.loads(json.dumps(s))["samples"] == 100
