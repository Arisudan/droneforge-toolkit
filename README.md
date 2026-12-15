# droneforge-toolkit

[![CI](https://github.com/Arisudan/droneforge-toolkit/actions/workflows/ci.yml/badge.svg)](https://github.com/Arisudan/droneforge-toolkit/actions/workflows/ci.yml)
[![CodeQL](https://github.com/Arisudan/droneforge-toolkit/actions/workflows/codeql.yml/badge.svg)](https://github.com/Arisudan/droneforge-toolkit/actions/workflows/codeql.yml)
![License](https://img.shields.io/badge/license-MIT-blue)

`flightlog` — small, dependency-free command line tool that analyses CSV logs exported from
Betaflight Blackbox with [`blackbox_decode`](https://github.com/betaflight/blackbox-tools).
Pure Python standard library, Python 3.9+.

## Install

```bash
pip install git+https://github.com/Arisudan/droneforge-toolkit.git
```

## Usage

```bash
blackbox_decode flight.BFL          # produces flight.01.csv
flightlog summary flight.01.csv          # human-readable
flightlog summary flight.01.csv --json   # machine-readable, for scripts and CI
```

Reports duration and sample rate, per-motor min/mean/max with saturation, gyro noise per axis,
and battery start/min/end voltage with sag.

## Roadmap

- [x] CSV loader, basic summary
- [x] Motor statistics and saturation
- [x] Gyro noise estimate per axis
- [x] Battery sag, `--json` output

## Safety

This toolkit only reads and analyses flight logs. It never arms, flashes or reconfigures a flight controller.

- Analyse logs with props off and the battery disconnected.
- Treat motor-saturation and battery-sag warnings as hints, not a flight clearance.
- Verify any setting change in your configurator before flying.

## Development

```bash
pip install -e ".[dev]"
ruff check . && pytest -q
```

Contributions welcome — open an issue first for anything large.
