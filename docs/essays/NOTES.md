# Resume notes — no-fabrication refactor + temp-0.7 (2026-05-29)

## ✅ MAJOR REFACTOR DONE: removed all fabrication / legacy / mock
User directive: "Improve all methods, no legacy/fake/mock ... no hard-coded
variables in the manuscript, all properly validated and auto-injected."

### What was fabricated before (now removed)
- `_analysis.fallback_call()` invented a disposition-consistent vote whenever a
  model reply was unparseable. At temp 0.7 this fabricated 29 votes for mistral,
  132 for smollm2 — fake data propping up "evaluability". DELETED.
- `_analysis._read_cache_entry()` legacy bare-string cache compat. DELETED.

### New honest model (scripts/llm/_analysis.py) — abstention, never fabricate
- `collect_votes(..., on_error="raise"|"tolerate")`: unparseable reply (or, when
  tolerated, unreachable model) -> **None** abstention, NEVER a fake vote.
  Returns (votes, unparsed_count, cache). Cache entries
  `{"call": str|None, "unparsed": bool}` so provenance survives replay.
- build_label_counts skips abstained scenarios; vote_variation reports n_unparsed;
  pairwise_disagreement compares only both-voted cells; evaluability_diagnostic:
  predicted_evaluable = (no constant classifier) AND (n_unparsed == 0).
- multi evaluate_model: ANY unparsed -> error "non-compliant: N unparseable
  response(s) (votes are never fabricated)". Field fallback_parses->unparsed_responses.
- trader demo stops with actionable non-compliance message.

### Tests: 31 pass (scripts/tests/test_llm_analysis.py), no mocks of the math.
ntqr library: 35 pass (reinstalled editable). Both green.

### Manuscript auto-injection (no hard-coded result vars) — TOKEN CHECK: MISSING NONE
- temperature injected: TEMP, DECODING, SAMPLING_LIMITATION.
- failure story: FAILURE_MODE_INTRO, ABSTRACT_FAILURE, NONCOMPLIANCE_NOTE,
  N_CONSTANT_FAIL, N_NONCOMPLIANT (constant vs non-compliant buckets).
- disagreement headline: ABSTRACT_DISAGREEMENT + DISAGREEMENT_NARRATIVE from the
  actual ranking (just added ABSTRACT_DISAGREEMENT — earlier edit had failed to
  land; now present, compiles, lints, token-check clean).
- recovery quality switches on mae==0; evaluable count on n_eval; §3.5 on coincide.
- _values.py compiles, ruff clean, black clean.

## STATUS: v3 low-temperature schema run completed and rendered
- Final v3 run:
  `.venv/bin/python scripts/llm/multi_llm_personas_evaluation.py --set temperature=0.1 --set timeout=45`.
  Prompt version `v3_binary_schema`, hash `4d157f84885a`.
- Current honest result: 1152/1152 persona-scenario cells parsed with the binary
  JSON Schema; 0 unparsed and 0 repair retries. Five models are algebraically
  evaluable. `smollm2:135m-instruct-q4_K_S` remains failed because all three
  personas are constant classifiers, not because parsing failed.
- Current recovery: best model `mistral:latest`, recovery MAE 0.011902 at Q=64;
  bootstrap 95% CI [0.000000, 0.037800]; validation matrix 9/9 checks passed.
- Current render surface: 16 embedded template figures, 16 parseable sidecars,
  standalone `render.py --check` clean, and targeted template PDF rendered at
  `output/pdf/ntqr_llm_personas_combined.pdf`.

## NEXT (run done = task-notification or /tmp/finish_clean.log shows DONE)
1. summary.json: unparsed_responses real per model; each evaluable model's
   recovery_stats.per_persona has exactly 3 rows (doubling-bug guard).
2. render.py + render --check (must say "3 files match the data").
3. Read rendered abstract/§3.2/§3.3 — confirm constant-vs-noncompliant split +
   disagreement narrative read well and match summary.json.
4. Visually check disagreement_vs_evaluability.png (6 points).
5. Update hand-written scripts/llm/README.md + outputs/llm/README.md: no-fabrication
   model (abstention/non-compliant, NO "fallback" wording), 64 scenarios, 6 models,
   temp 0.7. (outputs/llm/README already says 64.)
6. FULL VERIFY: ruff scripts/, black -l79 --check scripts/, pytest scripts/tests +
   python/tests (31 + 35), render --check, stale scan
   `grep -rn 'fallback\|fabricat\|mock' scripts/` -> only "never fabricated"
   honesty comments remain.

## Gotchas
- ntqr must be pip-installed editable (already reinstalled) or library tests fail.
- python/src has 6 pre-existing black-noncompliant files — DO NOT touch package.
- Manuscript GENERATED: edit templates + _values.py, then render. Persona names
  Optimist/Neutral/Pessimist only.
