# AGENTS.md — python/src/ntqr/

The `ntqr` package: logical/algebraic evaluation of noisy decision makers on
**unlabeled** data. Everything is exact symbolic algebra (SymPy) — no
probabilities, no labels required.

## What's re-exported from `__init__.py`

`import ntqr` gives you, among others:
`uciadult_label_counts`, `TrioLabelVoteCounts`, `TrioVoteCounts`,
`ErrorIndependentEvaluation`, `MajorityVotingEvaluation`,
`SupervisedEvaluation`. `__version__` is `"0.8"`. These are the entry points
the [`../../../../scripts/ntqr/`](../../../../scripts/ntqr/) orchestrators call —
**verify a signature here before writing code against it**, don't guess.

## Module map

| Module | Responsibility |
|--------|----------------|
| `statistics.py` | Builds the SymPy variables: `Q_label` (answer-key counts), `R_...` (response/label-response counts) via `AnswerKeyVariables`, `ResponseVariables`, `MClassifiersVariables` |
| `raxioms.py` | Invariant axioms in **label-response** (integer) spaces: `SimplexAxioms`, `MAxiomsIdeal` |
| `algebra.py` | Linear-expression helpers: `extract_coefficents`, `extract_constant` |
| `labels.py` | `Label` / `Labels` value types used in variable subscripts |
| `testsketches.py` | `QuestionAlignedDecisions` — observed agreement/disagreement summary statistics of a test |
| `evaluations.py` | Superclasses for axiom-based evaluations; `PossibleSet` / `ConsistentSet` logic |
| `alarms.py` | Logical alarms for misaligned classifiers (single-classifier and pairwise) |
| `plots.py` | Plotting helpers. **Note:** hardcodes `text.usetex=True` — see below |
| `r2/`, `r3/` | Concrete R=2 (binary) and R=3 (three-class) implementations |
| `notebooks/` | Tutorial Jupyter notebooks |

## Gotchas

- **`plots.py` forces LaTeX** (`text.usetex=True`). Without a TeX install,
  set `matplotlib.use("Agg")` and `plt.rcParams["text.usetex"]=False` before
  saving; mathtext renders the `$...$` labels fine. The plot orchestrator
  already does this.
- **R=2 and R=3 are parallel trees**, not a base/override pair. Match changes
  across both when the math applies to both.
- Evaluators return SymPy rationals/expressions, not floats. The orchestrators
  serialize them as `{"exact": <str>, "float": <double>}`.

## Style

`black -l 79`. Run `make` targets from [`../../`](../../AGENTS.md).
