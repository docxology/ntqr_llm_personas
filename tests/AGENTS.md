# tests/ — the pure cores, the claim check, and the render drift gate

| Module | Subject |
| --- | --- |
| `test_recovery.py` | `scripts/llm/_recovery.py` — the shared scoring core, with no persona and no network |
| `test_simulation.py` | `scripts/llm/_simulation.py` — the synthetic-judge harness |
| `test_bootstrap.py` | `scripts/llm/_bootstrap.py` — the scenario bootstrap of the recovery MAE |
| `test_validation_report.py` | `scripts/validation/statistical_validation_report.py` — the claim-check report |
| `test_manuscript_render.py` | Token substitution, source drift, the multi-model MAE range and mean, and required evidence for the worked example |
| `test_llm_analysis.py` | The LLM analysis path |

## Rules

- **The gate is the interpreter form**: `.venv/bin/python -m pytest tests/ -q`, and
  `.venv/bin/python -m pytest python/ -q` for the vendored `python/src/ntqr` library's own tests. Use
  `uv run` for neither: this project declares an empty package set, so `uv run` builds the workspace
  package instead of what the suite needs.
- **The suite runs offline by default.** `testpaths = ["tests"]`, `python_files = ["test_*.py"]`, and
  imports resolve through `pythonpath = ["scripts", "scripts/llm", "scripts/manuscript"]` — a test
  imports `_recovery` or `render` by bare name. A test that needs Ollama belongs to the opt-in LLM path
  and must not make the offline run depend on a model.
- **`test_manuscript_render.py` is a determinism gate, not a smoke test.** It is why a number typed
  into a template by hand is a failure: `render.py` raises on an unknown or leftover token, and
  `render.py --check` diffs a fresh render against what is on disk.
- **The report tests read generated summaries**, which are reproducible offline — check the claim, do
  not re-run the study to check it.
- **No fabricated votes in a fixture either.** An unparseable reply is an abstention and the model is
  reported non-compliant; a fixture that supplies the missing answer tests behaviour the study does not
  have.
- **Lint is explicit here**: `.venv/bin/ruff check scripts tests` and
  `.venv/bin/black --check -l 79 scripts tests` are the documented commands, so run them and say that
  you did.
