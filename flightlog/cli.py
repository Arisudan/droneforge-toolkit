"""Command line entry point: `flightlog summary <log.csv>`."""

from __future__ import annotations

import argparse
import sys

from .parser import load_csv
from .stats import gyro_noise, motor_imbalance, motor_stats


def cmd_summary(args: argparse.Namespace) -> int:
    log = load_csv(args.csv)
    print(f"samples:     {len(log)}")
    print(f"duration:    {log.duration_s:.2f} s")
    print(f"sample rate: {log.sample_rate_hz:.0f} Hz")
    motors = motor_stats(log, motor_max=args.motor_max)
    if motors:
        print("motors:")
        for m in motors:
            print(f"  {m.name}: min {m.minimum:.0f}  mean {m.mean:.0f}  max {m.maximum:.0f}"
                  f"  saturated {m.saturated_pct:.1f}%")
        print(f"  imbalance (max-min of means): {motor_imbalance(motors):.0f}")
    noise = gyro_noise(log)
    if noise:
        print("gyro noise (deg/s, high-frequency estimate):")
        for name, value in noise.items():
            print(f"  {name}: {value:.2f}")
    return 0


def main(argv: list[str] | None = None) -> int:
    p = argparse.ArgumentParser(prog="flightlog", description=__doc__)
    sub = p.add_subparsers(dest="cmd", required=True)
    s = sub.add_parser("summary", help="print a summary of a decoded log")
    s.add_argument("csv")
    s.add_argument("--motor-max", type=float, default=2047.0,
                   help="full-scale motor value in the log (default 2047, DSHOT)")
    s.set_defaults(func=cmd_summary)
    args = p.parse_args(argv)
    try:
        return args.func(args)
    except (OSError, ValueError) as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
