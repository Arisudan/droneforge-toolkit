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


def test_bad_file_returns_error(tmp_path, capsys):
    assert main(["summary", str(tmp_path / "nope.csv")]) == 2
    assert "error:" in capsys.readouterr().err
