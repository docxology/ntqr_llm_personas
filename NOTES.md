# Project: ntqr_llm_personas — relocation + status notes (2026-05-29)

Moved here from `~/Documents/GitHub/IntroductionToAlgebraicEvaluation` into the
workspace `projects/working/`, scaffolded from the canonical meta-template
`../../template/projects/templates/template_template/`.

## Layout (template-aligned)
- `scripts/llm/` — the method modules: `multi_llm_personas_evaluation.py`
  (6-model sweep), `trader_personas_evaluation.py` (single model), and the
  reusable core `_analysis.py` / `_personas.py` / `_llm.py`.
- `scripts/manuscript/` — the auto-injection pipeline: `_values.py` (reads the
  generated LLM, simulation, bootstrap, and validation JSON artifacts),
  `render.py` (fills `templates/*.tmpl`, fails loudly on any missing/leftover
  token), `templates/`.
- `scripts/{ntqr,baselines,configs}/`, `scripts/_common.py`, `_config.py`,
  `run_all.py` — the rest of the harness.
- `tests/` — analysis, recovery, simulation, bootstrap, validation-report, and
  manuscript-render regression tests.
- `python/` — the vendored `ntqr` library (installed editable into `.venv`).
- `outputs/llm/...` — generated data + figures (our pipeline's home).
- `manuscript/` — generated `manuscript.md`, `supplemental.md`, `README.md`.
- `docs/essays/` — the root conceptual essays + PDF.
- `figures/`, `docs/` — template scaffolding kept for future use.

## Verified green at this location (Python 3.13 venv)
- ruff: All checks passed
- black -l 79: clean
- tests/: 88 passed (analysis, schema/retry, simulation, bootstrap, validation,
  render/template contracts); python/ (ntqr lib): 35 passed
- `scripts/manuscript/render.py --check`: 3 files match the data

## Synthetic validation study (round 3, 2026-05-29)
- `scripts/llm/_simulation.py` (pure harness) + `scripts/sim/synthetic_recovery_study.py`
  (orchestrator) run the SAME `ErrorIndependentEvaluation` solver on synthetic
  judges with known ground truth — a deterministic (no-network) companion that
  generalises beyond the finite real evaluable model set. Manuscript §3.7 + Figs 5/6 + Tables 4/5.
- Findings (all token-injected, never hand-typed): recovery error ~1/√Q
  (slope -0.58, R²=0.989); imaginary-root alarm is sufficient-but-not-necessary
  (0% false alarm; ≤94% on anti-correlation; 0% on positive common-mode, which
  silently degrades recovery). Study output is byte-deterministic.
- `run_all.py` auto-discovers `scripts/sim/` and runs it offline by default.
  `render.py` depends on `outputs/sim/.../summary.json`; regenerate
  with `.venv/bin/python scripts/sim/synthetic_recovery_study.py`.

## Round 4 (2026-05-30): uncertainty + robustness + DRY refactor
- **Bootstrap** (`_bootstrap.py` + `scripts/sim/bootstrap_recovery_ci.py`): 95% CI
  on the then-current granite recovery MAE — point 0.010, CI [0.000, 0.033], 3% degenerate
  — from resampling the authored scenarios (cached votes, no Ollama). §3.1 + Fig 7.
- **Robustness** (`ensemble_robustness_sweep`): ~1/√Q slope holds across 4 diverse
  ensembles (band [-0.60,-0.50], R²≥0.986). §3.7 Table 6.
- **Tie-break** (`tie_break_sweep`): better-than-random tie-break exact to acc 0.82,
  inverts ≤85% toward random. New §3.8 + Fig 8 + Table 7.
- **Refactor**: extracted `scripts/llm/_recovery.py` (shared pure scoring core);
  `_analysis` re-exports it, `_simulation`/`_bootstrap` import it. Manuscript now
  9 figures; both sim studies deterministic. `render.py` also depends on
  `outputs/sim/bootstrap_recovery_ci/summary.json`.

## Round 5 (2026-05-30): EI-vs-MV trade-off + dead-code cleanup
- `compare_evaluators` + `mv_vs_ei_sweep` (in `_simulation.py`) run BOTH ntqr
  evaluators on the same synthetic draws → §3.9 + Fig 9 + Table 8. Honest
  crossover: EI more accurate when its assumption holds (best cell 1.43×, wins
  79%), MV more robust in the tie-break danger zone (EI MAE blows to ~1.1, wins
  18%). Answers the §3.5 "property of this vote pattern, not a theorem" question.
- Removed dead `VOTE_PATTERNS` constant. Manuscript now 10 figures.
- Round 6 hardening: added render-contract regressions for 10 embedded figures,
  sidecar existence, no leftover tokens, and no exact-recovery prose when the
  measured recovery MAE is nonzero. Bootstrap now writes
  `bootstrap_recovery_mae.data.json` alongside `summary.json` and the PNG.
- NOTE: a stray detached/background run of the synth orchestrator produced an
  empty log + stale summary once (race); always re-run foreground and confirm the
  summary has the expected top-level keys before rendering.

## Round 7 (2026-05-30): validation matrix + clarity pass
- Added `scripts/validation/statistical_validation_report.py`, producing
  `outputs/validation/statistical_validation/{summary.json,validation_matrix.data.json,validation_matrix.png}`.
  The report checks 9/9 load-bearing statistical claims: diagnostic agreement,
  real and bootstrap recovery below the sampling-noise floor, `1/sqrt(Q)`
  convergence, alarm false-positive control and common-mode blind spot,
  tie-break boundary, EI-vs-MV regimes, and parseable figure sidecars.
- At this stage the manuscript had 11 embedded figures and a reader-map section that separates
  what is observed, what is recovered without labels, and what is checked with
  authored truth or simulations.
- No background sweep is expected for this pass; regenerate with the foreground
  commands in `docs/VERIFICATION.md` and do not use `refresh=true` unless a new
  stochastic replicate is intentionally desired.

## Round 8 (2026-05-30): template render + prompt v2
- Replaced the main prompts with balanced schema prompts:
  `PROMPT_VERSION = "v2_balanced_schema"`, prompt hash `7f1b7d3209d4`.
  Cache keys are prompt-versioned, and each response record now stores raw reply,
  parse method, parsed call, unparsed status, prompt version, and prompt hash
  while remaining backward-compatible with old `{"call", "unparsed"}` records.
- Then-current six-model record: 6 requested, 1 evaluated (`gemma4:latest`, recovery
  MAE 0.026490), 5 non-compliant with explicit unparsed counts. Bootstrap CI is
  [0.000000, 0.066234], validation matrix is 9/9, and all 13 copied figure
  sidecars parse.
- Added prompt-compliance and scenario-hardness figures, full prompt-health
  tables, a full authored 64-scenario answer key in the supplemental, and a
  template-compatible hydration layer:
  `scripts/z_generate_manuscript_variables.py` writes `output/manuscript/`,
  `output/data/manuscript_variables.json`, and `output/figures/`.
- Targeted template render succeeds from `/Users/4d/Documents/GitHub/template`:
  `uv run python scripts/03_render_pdf.py --project ntqr_llm_personas`. The PDF
  is `output/pdf/ntqr_llm_personas_combined.pdf` with the template cover page,
  cross-referenced figures/tables/equations, and no unresolved tokens.

## Round 9 (2026-05-30): low-temperature binary schema headline
- Replaced the headline run with `PROMPT_VERSION = "v3_binary_schema"` at
  temperature 0.1. The Ollama request now passes a JSON Schema object requiring
  exactly `{"call": "bullish"|"bearish"}`, and invalid cells get one
  model-driven repair retry. No local coercion or fabricated votes.
- Current six-model record: 6 requested, 5 evaluated, 1 failed for true
  constant-classifier degeneracy (`smollm2:135m-instruct-q4_K_S`). All
  1152/1152 persona-scenario cells parsed; 0 unparsed and 0 repair retries.
  Best model is `mistral:latest` with recovery MAE 0.011902; bootstrap 95% CI
  [0.000000, 0.037800].
- The previous v2/t0.7 summary is preserved as `baseline_t0.7_summary.json` and
  plotted in `temperature_schema_comparison.png`. Current render surface: 15
  embedded figures and 15 copied figure sidecars in `output/figures/`.

### venv gotchas hit during the move (now fixed)
- A fresh `python -m venv` picked Python 3.14, on which ntqr's deps don't build.
  Rebuilt with **/opt/homebrew/bin/python3.13** explicitly.
- ntqr editable build (flit) needs `python/README.md` (+ LICENSE/CHANGELOG/etc.)
  which the first port omitted — those package metadata files are now copied in.
  Reinstall: `.venv/bin/python -m pip install -e python`.
- Removed template placeholder code that broke collection: `src/template_template/`,
  template `tests/test_*` + conftest/helpers, template `scripts/generate_*`, and the
  template `output/` tree. Our tests live in `tests/`, our code in `scripts/`+`python/`.

## No fabrication (per directive)
`fallback_call` / `_read_cache_entry` removed. Unparseable model replies are
abstentions (`None`), never invented votes. A model with any unparseable
response is reported non-compliant (excluded from the solve, still feeds the
disagreement comparison). Current v2 cache entries are append-only records with
raw response and parser diagnostics; legacy `{"call", "unparsed"}` entries still
load.

## In flight
- No known background run is intentionally active for this project. Treat the
  cached sweep as the experiment record unless a new stochastic replicate is
  explicitly desired.

## Cleanup left for you (not done — to avoid risk / preserve history)
- The ORIGINAL repo at `~/Documents/GitHub/IntroductionToAlgebraicEvaluation`
  is PRESERVED (incl. its `.git` history and old `.venv`). Delete it when
  you've confirmed this copy is good: `rm -rf <that path>`.
- Naming: `outputs/` remains the experiment-data root; `output/` is now the
  template-render root populated by `scripts/z_generate_manuscript_variables.py`.
- `pyproject.toml` / `uv.lock` are the template's defaults (numpy/scipy/pandas);
  our actual deps are `ntqr` (editable, from `python/`) + matplotlib + sympy +
  ruff/black/pytest. Update pyproject to match if you want `uv sync` to work.
