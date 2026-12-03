# AGENTS: ntqr_llm_personas

Technical specification for the algebraic-evaluation study that recovers
LLM-persona accuracies from unlabeled votes. The project is a standalone
checkout. Run the experiment and prepare the manuscript with the native
commands below. Follow the [pinned Template runbook](README.md#reproduce) to
render and validate the combined PDF and HTML.

## Purpose

Demonstrate, end to end on real local LLMs, that NTQR algebraic evaluation can
recover per-judge accuracies with no answer key — and that the binding condition
is *per-judge variation*, not ensemble disagreement. Ship a label-free
evaluability diagnostic that predicts which ensembles are solvable.

## Architecture

```text
ntqr_llm_personas/
├── scripts/
│   ├── llm/                       # method modules
│   │   ├── multi_llm_personas_evaluation.py   # 6-model sweep -> summary.json + 10 method/LLM figures
│   │   ├── trader_personas_evaluation.py      # single-model variant
│   │   ├── _recovery.py           # pure shared scoring core (safe_float/select_best/MAE)
│   │   ├── _simulation.py         # pure synthetic-judge harness (generate/solve/sweeps)
│   │   ├── _bootstrap.py          # pure scenario-bootstrap of the recovery MAE
│   │   └── _analysis.py / _personas.py / _llm.py   # LLM core + personas + Ollama client
│   ├── sim/                       # deterministic offline studies ->  outputs/sim/...
│   │   ├── synthetic_recovery_study.py   # convergence/alarm/tie-break/robustness/EI-vs-MV + 4 figs
│   │   └── bootstrap_recovery_ci.py      # CI on the real recovery MAE + 1 fig
│   ├── validation/                # offline claim-check report -> outputs/validation/...
│   ├── ntqr/ , baselines/         # NTQR demos and naive baselines
│   ├── manuscript/                # the auto-injection pipeline
│   │   ├── _values.py             # SINGLE SOURCE OF TRUTH for every number
│   │   ├── render.py              # {{TOKEN}} substitution; --check is the drift gate
│   │   └── templates/*.md.tmpl    # prose with {{TOKEN}} placeholders
│   └── run_all.py                 # auto-discovering driver (llm is opt-in; sim runs offline)
├── python/src/ntqr/               # vendored ntqr algebraic-evaluation library
├── outputs/llm/.../               # generated data (summary.json, per-model JSON) + figures
├── outputs/sim/.../               # synthetic-study + bootstrap summaries, sidecars, figures
├── outputs/validation/.../        # validation matrix summary, sidecar, PNG
├── docs/manuscript/               # GENERATED manuscript.md / supplemental.md / README.md
└── tests/                         # test_{llm_analysis,recovery,simulation,bootstrap,validation_report,manuscript_render}.py
```

## Key subsystems

### The evaluators (`python/src/ntqr/r2/evaluators.py`)

| Class | Role |
|-------|------|
| `ErrorIndependentEvaluation` | unsupervised recovery; prevalence quadratic → two solutions; imaginary root = error-correlation alarm |
| `MajorityVotingEvaluation` | simpler unsupervised baseline (also two solutions) |
| `SupervisedEvaluation` | answer-key truth, used only as a check |

### The shared recovery core (`scripts/llm/_recovery.py`)

Pure, persona-free scoring math reused by `_analysis`, `_simulation`, and
`_bootstrap`: `safe_float` (finite-guard), `mean_accuracy`, `select_best` (the
better-than-random tie-break), `accuracy_abs_errors`. `_analysis` re-exports
`safe_float`/`mean_accuracy`/`select_best` so existing callers/tests are
unchanged. One definition, three consumers — no duplicated tie-break logic.

### The deterministic offline studies (`scripts/sim/`, `scripts/llm/_simulation.py`, `_bootstrap.py`)

Companions to the real-model recovery ranking, all driving the **same**
`ErrorIndependentEvaluation` and needing no network.

- `_simulation.py` (pure harness) + `synthetic_recovery_study.py` (orchestrator)
  → `outputs/sim/synthetic_recovery_study/` + 4 figures. Pins: recovery error
  `~1/√Q` (no bias) with the slope stable across diverse ensembles
  (`ensemble_robustness_sweep`); the imaginary-prevalence alarm is
  sufficient-but-not-necessary (`correlation_sweep` — zero false alarms; blind to
  positive common-mode); the better-than-random tie-break inverts as judges
  approach random (`tie_break_sweep`); and the EI-vs-MV trade-off
  (`mv_vs_ei_sweep` / `compare_evaluators` — EI more accurate when its assumption
  holds, MV more robust in the danger zone).
- `_bootstrap.py` (pure) + `bootstrap_recovery_ci.py` (orchestrator) →
  `outputs/sim/bootstrap_recovery_ci/` + 1 figure + `.data.json` sidecar.
  Resamples the authored scenarios (from cached votes) to put a 95% CI on the
  real recovery MAE and report the degenerate-resample rate. The point estimate
  equals the headline MAE by construction.

`_values._simulation_values` / `_bootstrap_values` inject the `SIM_*` / `BOOT_*`
tokens; render fails loudly if either `summary.json` is missing (both are
deterministically reproducible with no network).

### The statistical validation report (`scripts/validation/`)

`statistical_validation_report.py` reads the generated LLM summary, simulation
summary, bootstrap summary, and figure sidecars, then writes
`outputs/validation/statistical_validation/{summary.json,validation_matrix.data.json,validation_matrix.png}`.
It checks the manuscript's load-bearing claims without calling models or
rerunning simulations: diagnostic agreement, recovery below the sampling-noise
floor, bootstrap CI, `1/sqrt(Q)` scaling, alarm behavior, common-mode blind spot,
tie-break boundary, EI-vs-MV regimes, and sidecar parseability. The manuscript
renders those checks in §3.10.

### The render pipeline (`scripts/manuscript/`)

| File | Role |
|------|------|
| `_values.py` | reads `outputs/llm/.../summary.json` + per-model JSON, `outputs/sim/.../summary.json`, and `outputs/validation/.../summary.json`; returns a flat `dict[str,str]` of ready-to-insert numbers and whole markdown tables |
| `render.py` | substitutes every `{{TOKEN}}`; raises on unknown/leftover tokens; `--check` diffs a fresh render against disk |
| `templates/` | `manuscript.md.tmpl`, `supplemental.md.tmpl`, `README.md.tmpl` |

## Patterns

- **Generated prose:** every number is a `{{TOKEN}}` injected from data — never
  hand-typed. `render.py --check` is the determinism gate.
- **No fabricated votes:** an unparseable model reply is an abstention; a model
  with any unparseable response is reported non-compliant, not invented.
- **Pure numeric core:** `scripts/llm/{_analysis,_recovery,_simulation,_bootstrap}.py`
  have no I/O and are unit-tested with no network and no Ollama.

## Verification

```bash
.venv/bin/python scripts/llm/multi_llm_personas_evaluation.py   # needs Ollama
.venv/bin/python scripts/sim/synthetic_recovery_study.py        # deterministic, no network
.venv/bin/python scripts/sim/bootstrap_recovery_ci.py           # deterministic, offline
.venv/bin/python scripts/validation/statistical_validation_report.py
.venv/bin/python scripts/manuscript/render.py
.venv/bin/python scripts/manuscript/render.py --check
.venv/bin/python -m pytest tests/ -q
.venv/bin/python -m pytest python/ -q
.venv/bin/ruff check scripts tests
.venv/bin/black --check -l 79 scripts tests
```

> Note: `uv run` builds the workspace package; this project sets an empty package
> set in `pyproject.toml`. Run scripts with `.venv/bin/python` directly.
