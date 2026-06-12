# AGENTS.md — python/tests/r3/

pytest coverage for the R=3 tree ([`../../src/ntqr/r3/`](../../src/ntqr/r3/AGENTS.md)).

| Test | Covers |
|------|--------|
| `test_r3_alarms.py` | R=3 alarm behavior |
| `test_r3_raxioms.py` | R=3 axioms of evaluation |

R=3 is less complete than R=2, so coverage is thinner here. Assert exact SymPy
values — no mocks. `black -l 79`.
