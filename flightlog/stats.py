"""Statistics computed from a loaded `Log`."""

from __future__ import annotations

import math
from dataclasses import dataclass

from .parser import Log


@dataclass
class MotorStat:
    name: str
    minimum: float
    mean: float
    maximum: float
    saturated_pct: float  # % of samples at or above `sat_fraction * motor_max`


def motor_stats(log: Log, motor_max: float = 2047.0, sat_fraction: float = 0.98) -> list[MotorStat]:
    """Per-motor min/mean/max and the share of time spent near full output."""
    out = []
    limit = motor_max * sat_fraction
    for name in log.columns("motor["):
        vals = [v for v in log.data[name] if not math.isnan(v)]
        if not vals:
            continue
        sat = 100.0 * sum(v >= limit for v in vals) / len(vals)
        out.append(MotorStat(name, min(vals), sum(vals) / len(vals), max(vals), sat))
    return out


def gyro_noise(log: Log) -> dict[str, float]:
    """Per-axis noise estimate: std-dev of the first difference divided by sqrt(2).

    Differencing removes slow manoeuvre content, so the result tracks high-frequency
    noise rather than stick-driven rotation. Units are those of the log (deg/s).
    """
    out = {}
    for name in log.columns("gyroADC["):
        vals = [v for v in log.data[name] if not math.isnan(v)]
        if len(vals) < 3:
            continue
        diffs = [b - a for a, b in zip(vals, vals[1:])]
        mean = sum(diffs) / len(diffs)
        var = sum((d - mean) ** 2 for d in diffs) / (len(diffs) - 1)
        out[name] = math.sqrt(var / 2.0)
    return out


def motor_imbalance(stats: list[MotorStat]) -> float:
    """Spread between the highest and lowest mean motor output (same units as the log)."""
    if not stats:
        return 0.0
    means = [s.mean for s in stats]
    return max(means) - min(means)
