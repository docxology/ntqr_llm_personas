# AGENTS.md — python/src/ntqr/notebooks/

Tutorial Jupyter notebooks shipped *inside* the package (so they install with
it and are reachable via `importlib.resources`).

| Notebook | Topic |
|----------|-------|
| `Tutorial.ipynb` | Entry-point walkthrough |
| `LogicOfUnsupervisedEvaluationTutorial.ipynb` | The core logic of label-free evaluation |
| `AlgebraAndGeometryOfNTQR.ipynb` | Algebraic/geometric framing |
| `ExactAlgebraicSolutionErrorIndependent.ipynb` | Exact error-independent solution |
| `HowManyIndependentAxioms.ipynb` | Counting independent axioms |
| `LogicalAlarmsMisalignedClassifiers.ipynb` | Logical alarms |
| `PossibleAndConsistentSet.ipynb` | Possible vs. consistent evaluation sets |

## Rules

- **Notebooks are documentation, not test infrastructure.** They are not run by
  `make test`. Don't wire CI to them.
- **Clear outputs before committing** to keep diffs reviewable, unless a
  rendered output is the point of the doc.
- These are packaged data files (see the package `__init__.py` use of
  `importlib.resources`). Renaming one may break a resource lookup — grep
  first.
