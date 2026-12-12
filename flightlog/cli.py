"""Command line entry point: `flightlog summary <log.csv> [--json]`."""

from __future__ import annotations

import argparse
import json
import sys

from .parser import load_csv
from .stats import summarize


def _print_text(s: dict) -> None:
    print(f"samples:     {s['samples']}")
    print(f"duration:    {s['duration_s']:.2f} s")
    print(f"sample rate: {s['sample_rate_hz']:.0f} Hz")
    if s["motors"]:
        print("motors:")
        for m in s["motors"]:
            print(f"  {m['name']}: min {m['minimum']:.0f}  mean {m['mean']:.0f}"
                  f"  max {m['maximum']:.0f}  saturated {m['saturated_pct']:.1f}%")
        print(f"  imbalance (max-min of means): {s['motor_imbalance']:.0f}")
    if s["gyro_noise"]:
        print("gyro noise (deg/s, high-frequency estimate):")
        for name, value in s["gyro_noise"].items():
            print(f"  {name}: {value:.2f}")
    b = s["battery"]
    if b:
        print(f"battery: start {b['start_v']:.2f} V  min {b['min_v']:.2f} V"
              f"  end {b['end_v']:.2f} V  sag {b['sag_v']:.2f} V")


def cmd_summary(args: argparse.Namespace) -> int:
    summary = summarize(load_csv(args.csv), motor_max=args.motor_max)
    if args.json:
        print(json.dumps(summary, indent=2))
    else:
        _print_text(summary)
    return 0


def main(argv: list[str] | None = None) -> int:
    p = argparse.ArgumentParser(prog="flightlog", description=__doc__)
    sub = p.add_subparsers(dest="cmd", required=True)
    s = sub.add_parser("summary", help="print a summary of a decoded log")
    s.add_argument("csv")
    s.add_argument("--motor-max", type=float, default=2047.0,
                   help="full-scale motor value in the log (default 2047, DSHOT)")
    s.add_argument("--json", action="store_true", help="emit machine-readable JSON")
    s.set_defaults(func=cmd_summary)
    args = p.parse_args(argv)
    try:
        return args.func(args)
    except (OSError, ValueError) as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
