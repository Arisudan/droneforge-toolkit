import pytest

from flightlog.parser import load_csv
from flightlog.stats import battery_stats, gyro_noise, motor_imbalance, motor_stats, summarize


def test_battery_stats(make_csv, sample_rows):
    b = battery_stats(load_csv(make_csv(sample_rows)))
    assert b.start_v == pytest.approx(16.0)
    assert b.min_v == pytest.approx(15.01)
    assert b.end_v == pytest.approx(15.01)
    assert b.sag_v == pytest.approx(0.99)


def test_battery_absent(make_csv):
    assert battery_stats(load_csv(make_csv([[0], [1000]], ["time (us)"]))) is None


def test_summarize_shape(make_csv, sample_rows):
    s = summarize(load_csv(make_csv(sample_rows)))
    assert s["samples"] == 100
    assert len(s["motors"]) == 4
    assert s["battery"]["sag_v"] == pytest.approx(0.99)
    assert set(s["gyro_noise"]) == {"gyroADC[0]", "gyroADC[1]", "gyroADC[2]"}


def test_gyro_noise_ignores_slow_ramp(make_csv):
    header = ["time (us)", "gyroADC[0]", "gyroADC[1]"]
    # axis 0: pure linear ramp (no noise); axis 1: alternating +/-1 noise
    rows = [[i * 1000, i * 3.0, (-1) ** i] for i in range(200)]
    noise = gyro_noise(load_csv(make_csv(rows, header)))
    assert noise["gyroADC[0]"] == pytest.approx(0.0, abs=1e-9)
    assert noise["gyroADC[1]"] == pytest.approx(1.4142, rel=0.02)


def test_gyro_noise_too_few_samples(make_csv):
    header = ["time (us)", "gyroADC[0]"]
    assert gyro_noise(load_csv(make_csv([[0, 1], [1000, 2]], header))) == {}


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
