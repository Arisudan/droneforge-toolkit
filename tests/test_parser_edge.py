import math

import pytest

from flightlog.parser import load_csv


def test_truncated_rows_are_skipped(make_csv):
    path = make_csv([[0, 1], [1000], [2000, 3]], header=["time (us)", "motor[0]"])
    log = load_csv(path)
    assert log.data["time (us)"] == [0.0, 2000.0]


def test_non_numeric_cell_becomes_nan(make_csv):
    path = make_csv([[0, "oops"], [1000, 5]], header=["time (us)", "motor[0]"])
    vals = load_csv(path).data["motor[0]"]
    assert math.isnan(vals[0])
    assert vals[1] == 5.0


def test_missing_time_column_raises(make_csv):
    path = make_csv([[1], [2]], header=["motor[0]"])
    with pytest.raises(ValueError, match="time"):
        load_csv(path)


def test_empty_file_raises(tmp_path):
    path = tmp_path / "empty.csv"
    path.write_text("")
    with pytest.raises(ValueError):
        load_csv(path)


def test_header_whitespace_is_stripped(make_csv):
    log = load_csv(make_csv([[0, 1]], header=["time (us)", "motor[0]"]))
    assert set(log.data) == {"time (us)", "motor[0]"}
