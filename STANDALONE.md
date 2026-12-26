# Standalone guide

`the_world_is_not_enough` (ELEKTRA) is a self-contained BOND-suite film package with its own `vendor/bond-api` contract copy.

```bash
uv sync --frozen --extra dev
uv run pytest tests/ --cov=src --cov-fail-under=90
uv run python scripts/z_generate_manuscript_variables.py
```

See [docs/README.md](docs/README.md), [docs/manuscript/README.md](docs/manuscript/README.md), and [docs/package-maintenance.md](docs/package-maintenance.md).
