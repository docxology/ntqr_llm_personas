# AGENTS.md — python/tests/

pytest suite for the `ntqr` package. Layout mirrors `src/ntqr/`: top-level
tests for shared modules, `r2/` and `r3/` for the per-response-count trees.

## Running

- `make test` from [`../`](../AGENTS.md) (preferred), or `pytest` from this
  folder. The summary baseline for the suite is ~35 passing tests.

## Files

| Test | Covers |
|------|--------|
| `test_alarms.py` | `ntqr.alarms` |
| `test_algebra.py` | `ntqr.algebra` |
| `test_evaluations.py` | `ntqr.evaluations` |
| `test_raxioms.py` | `ntqr.raxioms` |
| `test_statistics.py` | `ntqr.statistics` |
| `test_testsketches.py` | `ntqr.testsketches` |
| `r2/` | R=2 datasketches, evaluators, alarms, raxioms, evaluations |
| `r3/` | R=3 alarms, raxioms |

## Rules

- **No mocks for the algebra.** These tests assert exact SymPy values; mocking
  defeats the point. Test against real `ntqr` objects.
- Add a test in the subfolder matching the module under test (`r2/` for R=2,
  `r3/` for R=3, top level for shared modules).
- Style: `black -l 79`.
