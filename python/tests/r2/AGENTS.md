# AGENTS.md — python/tests/r2/

pytest coverage for the R=2 tree ([`../../src/ntqr/r2/`](../../src/ntqr/r2/AGENTS.md)).

| Test | Covers |
|------|--------|
| `test_datasketches.py` | `r2.datasketches` |
| `test_evaluators.py` | `r2.evaluators` (the public evaluators) |
| `test_r2_alarms.py` | R=2 alarm behavior |
| `test_r2_raxioms.py` | R=2 integer-space axioms |
| `test_r2evaluations.py` | R=2 finite-set evaluations |

Assert exact SymPy values — no mocks. `black -l 79`.
