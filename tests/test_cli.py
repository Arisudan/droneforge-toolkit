import json

from flightlog.cli import main


def test_summary(make_csv, sample_rows, capsys):
    assert main(["summary", str(make_csv(sample_rows))]) == 0
    out = capsys.readouterr().out
    assert "samples:     100" in out
    assert "1000 Hz" in out


def test_summary_motors(make_csv, sample_rows, capsys):
    assert main(["summary", str(make_csv(sample_rows))]) == 0
    out = capsys.readouterr().out
    assert "motor[0]: min 500" in out
    assert "imbalance" in out


def test_summary_gyro_noise(make_csv, sample_rows, capsys):
    assert main(["summary", str(make_csv(sample_rows))]) == 0
    out = capsys.readouterr().out
    assert "gyro noise" in out
    assert "gyroADC[1]:" in out


def test_summary_battery(make_csv, sample_rows, capsys):
    assert main(["summary", str(make_csv(sample_rows))]) == 0
    assert "sag 0.99 V" in capsys.readouterr().out


def test_summary_json(make_csv, sample_rows, capsys):
    assert main(["summary", str(make_csv(sample_rows)), "--json"]) == 0
    data = json.loads(capsys.readouterr().out)
    assert data["samples"] == 100
    assert data["battery"]["start_v"] == 16.0
    assert data["motors"][0]["name"] == "motor[0]"


def test_bad_file_returns_error(tmp_path, capsys):
    assert main(["summary", str(tmp_path / "nope.csv")]) == 2
    assert "error:" in capsys.readouterr().err
