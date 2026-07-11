# Usage

## Installation

Clone the repository and install dependencies:

```bash
uv sync
```

## Running

Via the CLI entrypoint:

```bash
uv run secondbrain                          # production defaults
uv run --env-file .env secondbrain          # dev settings
```

Or as a Python module:

```bash
uv run python -m secondbrain
```

## Environment Variables

| Variable    | Default    | Description                          |
|-------------|------------|--------------------------------------|
| `LOG_LEVEL` | `INFO`     | Console log level (DEBUG, INFO, …)   |
| `LOG_FILE`  | `app.log`  | Path to the log file                 |

Copy `.env.example` to `.env` for development defaults, then run with `uv run --env-file .env`.

## Log Output

Both stderr and the rotating log file use the same compact layout:

```text
2026-07-11 12:34:56 | INF | secondbrain.app:main:57 | Hello from secondbrain!
```

Timestamps use local time at whole-second precision. Standard Loguru levels are
shown as `TRC`, `DBG`, `INF`, `SUC`, `WRN`, `ERR`, and `CRT`. Source module,
function, and line fields remain present, and exception tracebacks follow the log
entry when available. The stderr threshold is controlled by `LOG_LEVEL`; the file
sink records `DEBUG` and above.
