import json

import pytest

from flightlog.cli import main


def test_motor_max_changes_saturation(make_csv, sample_rows, capsys):
    assert main(["summary", str(make_csv(sample_rows)), "--motor-max", "651", "--json"]) == 0
    data = json.loads(capsys.readouterr().out)
    assert data["motors"][3]["saturated_pct"] == pytest.approx(22.0)


def test_missing_time_column_is_reported(make_csv, capsys):
    path = make_csv([[1], [2]], header=["motor[0]"])
    assert main(["summary", str(path)]) == 2
    assert "error:" in capsys.readouterr().err


def test_subcommand_is_required():
    with pytest.raises(SystemExit) as exc:
        main([])
    assert exc.value.code == 2
