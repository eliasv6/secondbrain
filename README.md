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
