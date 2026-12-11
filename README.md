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
flightlog summary flight.01.csv
```

## Roadmap

- [x] CSV loader, basic summary
- [x] Motor statistics and saturation
- [ ] Gyro noise estimate per axis
- [ ] Battery sag, `--json` output

## Development

```bash
pip install -e ".[dev]"
ruff check . && pytest -q
```

Contributions welcome — open an issue first for anything large.
