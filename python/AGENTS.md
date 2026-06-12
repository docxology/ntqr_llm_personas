# AGENTS: python/

The vendored `ntqr` algebraic-evaluation library — a standalone, src-layout
Python package. The study's scripts import it as `ntqr.*`; this folder is the
package itself, not the study harness.

## Contents

| Path | Role |
|------|------|
| `src/ntqr/` | The package source (the `r2` evaluators drive the study's recovery) |
| `tests/` | Package test suite: `test_alarms.py`, `test_algebra.py`, `test_evaluations.py`, `test_raxioms.py`, `test_statistics.py`, `test_testsketches.py`, plus `r2/`, `r3/` |
| `pyproject.toml` | Package metadata and dependencies |
| `Makefile` | `make checklist` → lint + typehint + test; also `black`, `clean` |
| `MANIFEST.in` | Sdist include rules |
| `CHANGELOG.md` | Package release history |
| `ACKNOWLEDGEMENTS.md`, `LICENSE.txt` | Attribution and license |

## Rules

- **Imports resolve as `ntqr.*`.** This is a src-layout package; the importable
  code is under `src/ntqr/`. Don't add top-level modules beside `src/`.
- **This is vendored, upstream-style code** — keep changes minimal and aligned
  with the upstream `ntqr` library. The study's own logic lives in `../scripts/`,
  not here.
- Tests run with `make test` (`pytest tests/`) or, from the project root,
  `.venv/bin/python -m pytest python/ -q`.
- Format with `black -l 79` (see `Makefile`); the project lints with `ruff`.

## See Also

- [README.md](README.md) — package install/usage index
- [src/AGENTS.md](src/AGENTS.md) — source-root rules; deeper logic in `src/ntqr/`
- [../README.md](../README.md) — project overview
- [../AGENTS.md](../AGENTS.md) — project agent guide (the `python/src/ntqr/` evaluators)
