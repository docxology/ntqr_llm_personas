# AGENTS.md — python/src/ntqr/r3/

The R=3 (three-class) implementation. The number of decision patterns for N
responders is 3^N; the axioms are built up from the N=1 case outward.

| Module | Responsibility |
|--------|----------------|
| `raxioms.py` | R=3 axioms of evaluation, built from N=1 single-responder statistics up through pairwise (N=2) and beyond |
| `evaluations.py` | Finite-set evaluations for the three-response case |
| `__init__.py` | Module docstring only |

## Rules

- This tree parallels [`../r2/`](../r2/AGENTS.md). When a change to the axioms
  or evaluation logic generalizes across response counts, apply it to both.
- R=3 is less complete than R=2 (no `evaluators.py`, `examples.py`, or
  `plots.py` here). Don't assume an R=2 symbol exists in R=3 — check first.
- Style: `black -l 79`.
