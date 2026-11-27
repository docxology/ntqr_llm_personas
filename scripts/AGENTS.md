# scripts/ — the offline studies, the LLM path, and the number source

`scripts/` is where the study is run; run native studies and manuscript preparation from the project root. The [reproduction guide](../README.md#reproduce) pins the external renderer for the publication artifacts.

| Subdirectory | What it holds |
| --- | --- |
| `llm/` | The method modules over real local LLMs: `multi_llm_personas_evaluation.py` (the 6-model sweep → `summary.json` + 10 figures), `trader_personas_evaluation.py`, and the pure cores `_recovery.py`, `_simulation.py`, `_bootstrap.py`, with `_analysis.py`, `_personas.py`, `_llm.py` for the LLM core and the Ollama client |
| `sim/` | The deterministic offline studies → `outputs/sim/…`: `synthetic_recovery_study.py`, `bootstrap_recovery_ci.py` |
| `validation/` | The offline claim-check report → `outputs/validation/…` |
| `manuscript/` | `_values.py` (the single source of truth for every number), `render.py` (`{{TOKEN}}` substitution; `--check` is the drift gate), `templates/*.md.tmpl` |
| `ntqr/`, `baselines/` | NTQR demos and naive baselines |
| `run_all.py` | The auto-discovering driver: `llm` is opt-in, `sim` runs offline |
| `_common.py`, `_config.py`, `configs/` | Shared helpers and run configuration |
| `z_generate_manuscript_variables.py` | The token generation entry point |

## Rules

- **The pure cores stay pure.** `_recovery.py` (scoring: `safe_float`, `mean_accuracy`, `select_best`,
  `accuracy_abs_errors`), `_simulation.py` and `_bootstrap.py` carry no persona and no network, which
  is why the orchestrators and the tests can both drive them. One definition, three consumers — the
  tie-break logic in particular is not duplicated anywhere else.
- **The LLM path is opt-in; the simulation path is offline.** `run_all.py` auto-discovers, running the
  deterministic studies without network and the model sweeps only when asked. A study that needs Ollama
  must not become a prerequisite for the offline ones.
- **Every number comes from `manuscript/_values.py`, and prose carries `{{TOKEN}}` placeholders.**
  `render.py --check` is the drift gate: it fails when a template token has no value, so a number
  typed into prose directly is a defect rather than a style preference.
- **Scripts write under `outputs/`, and the root `manuscript/` is generated** by rendering the
  templates. Regenerate; never hand-edit either.
- **These modules are imported as top-level modules**: `pyproject.toml` sets
  `pythonpath = ["scripts", "scripts/llm", "scripts/manuscript"]`, so `_recovery`, `render` and friends
  resolve by bare name. A package-relative import inside `scripts/` therefore breaks the test
  collection that the project depends on — sibling imports are absolute here.
- **No fabricated votes.** An unparseable model reply is an abstention and a model with any unparseable
  response is reported non-compliant. Inventing the missing answer is the one thing this study cannot
  survive, since its claim is about recovering accuracies from votes that exist.
- **Run with `.venv/bin/python`, not `uv run`.** The project declares an empty package set, so `uv run`
  builds the workspace package and does not give you the interpreter this code expects.
