# AGENTS.md — repository root

Guidance for AI agents working anywhere in this repository. Each folder has its
own `AGENTS.md` narrowing this guidance to that folder; read the most specific
one for the directory you are editing.

## What this repository is

`IntroductionToAlgebraicEvaluation` is the development repo for **NTQR** —
algebraic/logical evaluation of noisy decision makers (classifiers, LLMs,
humans) on **unlabeled** data. The math is exact and probability-free: it
derives which group evaluations are logically consistent with how agents agree
and disagree. `N,T,Q,R` = number of classifiers, tests, questions, responses.

Two layers live here:

1. **The real package** — `python/` contains the installable `ntqr` package
   (source under `python/src/ntqr/`), its tests, and its Sphinx docs. This is
   the upstream, published artifact. Treat it as the source of truth.
2. **The augmented local layer** — `scripts/` (thin orchestrators that call the
   real `ntqr` methods plus simple non-ntqr baselines) and `outputs/`
   (generated results), added on top of the real package for hands-on
   exploration. Per-folder `AGENTS.md`/`README.md` are part of this layer.

## Layout

| Path | What |
|------|------|
| `python/` | The real `ntqr` package (src, tests, docs) |
| `scripts/` | Thin orchestrators: `scripts/ntqr/` (real methods), `scripts/baselines/` (non-ntqr comparisons), `run_all.py` |
| `outputs/` | Generated results, one subfolder per orchestrator. **Generated — do not hand-edit.** |
| `img/` | Figures used by the root essays |
| `*.md`, `*.nb`, `*.pdf` (root) | Conceptual essays and Mathematica notebook |

## Environment & commands (verified)

```bash
python3 -m venv .venv && . .venv/bin/activate
pip install -e python                 # install the real ntqr package (editable)
python scripts/run_all.py             # run every orchestrator -> outputs/
python scripts/ntqr/error_independent_evaluation.py   # run one orchestrator
cd python && make test                # pytest tests/  (35 tests)
cd python && make checklist           # pylint + mypy + pytest
```

Code style for the package: `black -l 79` (line length 79), enforced via
`python/Makefile`. The orchestrators in `scripts/` follow the same style.

## Conventions for agents

- **Python, not bun/node.** This is a Python scientific package.
- **Don't fabricate the math.** When unsure of a method's behavior, run it in
  the venv against the bundled example data (`ntqr.r2.examples`) and observe —
  the package is small and fast.
- **`outputs/` is disposable.** Regenerate with `python scripts/run_all.py`;
  never edit results by hand.
- **`scripts/` stays thin.** Orchestrators import the real `ntqr` and write
  results; analysis/algebra belongs in the package, not the scripts.
- **Verify, don't assert.** Claims about results must cite the actual file in
  `outputs/` or captured stdout.
