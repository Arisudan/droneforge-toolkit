# Changelog

## Unreleased

- Add CONTRIBUTING guide and a safety section in the README.
- Expand test coverage: parser edge cases, `Log` properties, motor saturation,
  gyro noise, battery stats, summary and CLI options.

## 0.1.0

- Parse `blackbox_decode` CSV logs without third-party dependencies.
- Motor statistics and saturation detection.
- Per-axis gyro noise estimate.
- Battery sag statistics and `--json` output.
- `flightlog summary` command with `--motor-max`.
