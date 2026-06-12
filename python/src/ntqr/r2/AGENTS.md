# AGENTS.md — python/src/ntqr/r2/

The R=2 (binary classification) implementation. A single classifier's
evaluation is the integer triple `(Q_a, R_a_a, R_b_b)`.

| Module | Responsibility |
|--------|----------------|
| `evaluators.py` | Public evaluators re-exported from the package root: `ErrorIndependentEvaluation`, `MajorityVotingEvaluation`, `SupervisedEvaluation`. Has a runnable `__main__` (`python -m ntqr.r2.evaluators`) |
| `evaluations.py` | `SingleClassifierEvaluations` and the finite-set evaluation machinery |
| `datasketches.py` | `LabelVoteCounts`, `TrioLabelVoteCounts`, `TrioVoteCounts` — exact (integer-ratio) and float views of vote counts |
| `raxioms.py` | R=2 axioms in **integer** space |
| `paxioms.py` | R=2 axioms in **percentage** (rational) space |
| `examples.py` | `uciadult_label_counts` — the bundled UCI Adult trio-classifier data used by all orchestrators |
| `uci_adult_20240415.py` | Raw UCI Adult evaluation data (three NN classifiers) |
| `plots.py` | `plot_evaluations` and friends (LaTeX-by-default — see package AGENTS) |

## Rules

- `examples.uciadult_label_counts` is the **canonical fixture**. The baseline
  orchestrators ([`../../../../../scripts/baselines/`](../../../../../scripts/baselines/))
  read it directly; the ntqr orchestrators feed it to the evaluators. Don't
  mutate it.
- Mirror any axiom/evaluation change against [`../r3/`](../r3/AGENTS.md) when the
  math generalizes.
- Verify the exact constructor/method signature here before calling it from a
  script. Style: `black -l 79`.
