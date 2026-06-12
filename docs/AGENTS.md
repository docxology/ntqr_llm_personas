# docs/ — ntqr_llm_personas documentation hub

## Overview

Technical documentation for the algebraic-evaluation study that recovers
LLM-persona accuracies from unlabeled votes. The manuscript is a **generated**
artifact (templates + data → render); these docs describe the software that
produces it.

## Files

| File | Purpose |
|------|---------|
| `README.md` | human-readable index + getting started |
| `AGENTS.md` | this file — directory index and agent instructions |
| `architecture.md` | system layers and the full data flow |
| `rendering_pipeline.md` | the `{{TOKEN}}`-injection pipeline and the `--check` drift gate |
| `manuscript_guide.md` | how to author/extend the manuscript |
| `testing_philosophy.md` | zero-mock + no-fabricated-data |
| `VERIFICATION.md` | post-change verification routine |
| `essays/` | conceptual background on algebraic evaluation |

## Project structure

```text
ntqr_llm_personas/
├── python/src/ntqr/               # vendored algebraic-evaluation library (editable)
├── scripts/
│   ├── llm/                       # the experiment: personas, Ollama client, pure
│   │   ├── _personas.py           #   numeric core, the six-model orchestrator
│   │   ├── _llm.py  _analysis.py  _simulation.py
│   │   └── multi_llm_personas_evaluation.py
│   ├── sim/                       # synthetic + bootstrap validation studies (§3.1, §3.7-3.9)
│   ├── validation/                # statistical_validation_report.py (§3.10)
│   ├── ntqr/  baselines/          # NTQR method demos + naive baselines
│   ├── manuscript/                # the render pipeline
│   │   ├── _values.py             #   single source of truth for every {{TOKEN}}
│   │   ├── render.py              #   token substitution; --check = drift gate
│   │   └── templates/*.md.tmpl
│   └── run_all.py                 # auto-discovering driver (llm is opt-in; sim offline)
├── outputs/llm/.../               # summary.json, per-model JSON, 10 method/LLM figures
├── outputs/sim/.../               # synthetic-study + bootstrap summaries + figures
├── outputs/validation/.../        # validation-matrix summary, sidecar, PNG
├── manuscript/                    # GENERATED manuscript.md / supplemental.md / README.md
├── tests/                         # test_{llm_analysis,recovery,simulation,bootstrap,validation_report,manuscript_render}.py
└── docs/                          # this directory
```

## Key conventions

- **Generated prose**: numbers are `{{TOKEN}}`s filled from generated JSON
  artifacts by `_values.py` — never typed into a `.tmpl`. `render.py --check` is
  the gate.
- **No fabrication**: unparseable model replies are abstentions; a model with any
  unparseable response is non-compliant, never solved on invented votes.
- **Zero-mock**: no `unittest.mock` / `@patch`; tests run real code on real data.
- **Edit the `.tmpl`, never the `.md`**: the rendered manuscript is overwritten on
  every render.
- **Run with `.venv/bin/python`**: `pyproject.toml` declares an empty package set
  (research harness, not a distribution); the vendored `ntqr` is the editable install.

## Reading order

1. `README.md` — orientation and quick start
2. `architecture.md` — layers and data flow
3. `rendering_pipeline.md` — how validated numbers reach the prose
4. `manuscript_guide.md` — authoring conventions
5. `testing_philosophy.md` — test requirements before writing code
6. `VERIFICATION.md` — run after every change

## See also

- [../AGENTS.md](../AGENTS.md) — project-level technical specification
- [../README.md](../README.md) — project overview
- [../manuscript/manuscript.md](../manuscript/manuscript.md) — the generated study
