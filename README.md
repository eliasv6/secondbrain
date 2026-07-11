# secondbrain

## Installation

Clone the repository and install dependencies:

```bash
uv sync
```

## Usage

Run via the CLI entrypoint:

```bash
uv run secondbrain
```

With the development environment:

```bash
uv run --env-file .env secondbrain
```

Or via the Python module:

```bash
uv run python -m secondbrain
```

## Environment Variables

`.env.example` is the template; copy it to `.env` for development. `LOG_LEVEL` controls the console log level and defaults to `INFO` (set it to `DEBUG` in `.env` for verbose output). `LOG_FILE` defaults to `app.log` and sets the log file path. `uv run --env-file .env` loads the development environment explicitly; it is not auto-loaded.

Console and file logs use a compact, whole-second format with abbreviated levels:

```text
2026-07-11 12:34:56 | INF | secondbrain.app:main:57 | Hello from secondbrain!
```

The standard abbreviations are `TRC`, `DBG`, `INF`, `SUC`, `WRN`, `ERR`, and
`CRT`. The console uses `LOG_LEVEL`; the rotating file sink records `DEBUG` and
above.

## Testing

Run tests:

```bash
uv run pytest
```

Run tests with coverage:

```bash
uv run pytest --cov
```

## Documentation

Preview docs locally:

```bash
uv run python scripts/serve_docs.py
```

Build static docs:

```bash
uv run mkdocs build
```
