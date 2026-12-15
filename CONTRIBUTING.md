# Contributing

Thanks for helping out. This project is a small, dependency-free log analyser.

## Setup

```bash
pip install -e ".[dev]"
ruff check . && pytest -q
```

## Guidelines

- Keep the runtime dependency-free (standard library only).
- Add or update tests with every behaviour change.
- Keep pull requests small and focused; open an issue first for anything large.
- Line length is 100 (see `pyproject.toml`).

## Safety

The toolkit only reads and analyses logs. Changes must never add code that arms,
flashes or reconfigures a flight controller.
