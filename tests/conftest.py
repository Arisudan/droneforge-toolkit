import pytest


@pytest.fixture
def make_csv(tmp_path):
    """Write a synthetic blackbox_decode-style CSV and return its path."""

    def _make(rows, header=None):
        header = header or [
            "loopIteration", "time (us)",
            "motor[0]", "motor[1]", "motor[2]", "motor[3]",
            "gyroADC[0]", "gyroADC[1]", "gyroADC[2]",
            "vbatLatest (V)",
        ]
        path = tmp_path / "log.csv"
        lines = [", ".join(header)] + [", ".join(str(v) for v in r) for r in rows]
        path.write_text("\n".join(lines) + "\n")
        return path

    return _make


@pytest.fixture
def sample_rows():
    # 1 kHz, 100 samples (0.099 s)
    rows = []
    for i in range(100):
        rows.append([i, i * 1000, 500 + i, 520 + i, 540 + i, 560 + i,
                     (-1) ** i, 2 * (-1) ** i, 0, 16.0 - i * 0.01])
    return rows
