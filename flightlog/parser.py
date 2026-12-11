"""Load a CSV exported by `blackbox_decode` into column lists."""

from __future__ import annotations

import csv
import math
from dataclasses import dataclass, field
from pathlib import Path

TIME_COL = "time (us)"


@dataclass
class Log:
    data: dict[str, list[float]] = field(default_factory=dict)

    def __len__(self) -> int:
        return len(self.data.get(TIME_COL, []))

    def columns(self, prefix: str) -> list[str]:
        """Column names starting with `prefix`, e.g. 'motor[' -> motor[0]..motor[3]."""
        return [c for c in self.data if c.startswith(prefix)]

    @property
    def duration_s(self) -> float:
        t = self.data.get(TIME_COL, [])
        return (t[-1] - t[0]) / 1e6 if len(t) > 1 else 0.0

    @property
    def sample_rate_hz(self) -> float:
        d = self.duration_s
        return (len(self) - 1) / d if d > 0 else 0.0


def _num(cell: str) -> float:
    try:
        return float(cell)
    except ValueError:
        return math.nan


def load_csv(path: str | Path) -> Log:
    with open(path, newline="") as fh:
        reader = csv.reader(fh)
        header = [h.strip() for h in next(reader, [])]
        data: dict[str, list[float]] = {h: [] for h in header}
        for row in reader:
            if len(row) != len(header):
                continue  # skip truncated trailing rows
            for name, cell in zip(header, row):
                data[name].append(_num(cell))
    if TIME_COL not in data:
        raise ValueError(f"missing '{TIME_COL}' column: not a blackbox_decode CSV?")
    return Log(data)
