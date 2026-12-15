import pytest

from flightlog.parser import TIME_COL, Log
from flightlog.stats import gyro_noise


def _log(vals):
    return Log({TIME_COL: list(range(len(vals))), "gyroADC[0]": vals})


def test_constant_signal_has_zero_noise():
    assert gyro_noise(_log([5.0] * 10))["gyroADC[0]"] == pytest.approx(0.0)


def test_linear_ramp_has_zero_noise():
    assert gyro_noise(_log([float(i) for i in range(20)]))["gyroADC[0]"] == pytest.approx(0.0)


def test_too_few_samples_are_skipped():
    assert gyro_noise(_log([1.0, 2.0])) == {}


def test_noisier_signal_scores_higher():
    quiet = gyro_noise(_log([(-1.0) ** i for i in range(50)]))["gyroADC[0]"]
    loud = gyro_noise(_log([5.0 * (-1.0) ** i for i in range(50)]))["gyroADC[0]"]
    assert loud > quiet > 0
