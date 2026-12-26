# API and CLI index — ntqr_llm_personas

| Unit | Location | Purpose |
| --- | --- | --- |
| LLM vote collection/simulation CLIs | `scripts/llm/*.py` | Run persona evaluations, collect/replay votes, and emit `outputs/llm/...` artifacts |
| Simulation CLIs | `scripts/sim/*.py` | Synthetic recovery studies and bootstrap confidence intervals |
| Validation CLIs | `scripts/validation/*.py` | Statistical validation reports over generated outputs |
| Manuscript renderer | `scripts/manuscript/render.py` | Hydrate `{{TOKEN}}` templates from generated JSON; `--check` is the drift gate |
| Variable registry | `scripts/manuscript/_values.py` | Token-to-artifact bindings injected into manuscript prose |
| Vendored NTQR library | `python/src/ntqr/` | Editable-installed algebraic evaluation package used by the study scripts |
| Tests | `tests/` | Unit/render/recovery/simulation/validation contract tests |

Detailed rendering and data-flow contracts live in
[../rendering_pipeline.md](../rendering_pipeline.md) and
[../manuscript_guide.md](../manuscript_guide.md).
