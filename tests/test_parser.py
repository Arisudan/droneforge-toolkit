import pytest

from flightlog.parser import load_csv


def test_basic_load(make_csv, sample_rows):
    log = load_csv(make_csv(sample_rows))
    assert len(log) == 100
    assert log.duration_s == pytest.approx(0.099)
    assert log.sample_rate_hz == pytest.approx(1000)
    assert len(log.columns("motor[")) == 4


def test_missing_time_column(make_csv):
    path = make_csv([[1, 2]], header=["a", "b"])
    with pytest.raises(ValueError):
        load_csv(path)


def test_truncated_row_skipped(make_csv, sample_rows, tmp_path):
    path = make_csv(sample_rows)
    with open(path, "a") as fh:
        fh.write("100, 100000, 5\n")  # truncated
    assert len(load_csv(path)) == 100
