# Testing

Use the [locked environment and vendored library](../../README.md#reproduce).
From the repository root, run the [CI workflow](../../.github/workflows/ci.yml)
checks locally.

```bash
.venv/bin/python -m pytest tests/ --cov --cov-config=.coveragerc.ci
.venv/bin/python scripts/manuscript/render.py --check
```

The [manuscript workflow](../../.github/workflows/manuscript-validation.yml)
also checks rendered hashes. With Python 3.12, write its output to a fresh
temporary directory.

```bash
render_dir="$(mktemp -d)" || exit 1
python3.12 .github/checks/render_manuscript.py --root . --output-dir "$render_dir" --formats md
python3.12 .github/checks/render_manuscript.py --root . --output-dir "$render_dir" --check
```

Hosted checks depend on GitHub Actions being enabled. Verify the run for the
commit under review or record the local results explicitly. See the
[full verification routine](../verification.md) for the library tests and lint.
Keep tests deterministic, offline, and based on real files or crafted temporary
fixtures.
