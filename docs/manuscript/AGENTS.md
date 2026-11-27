# AGENTS: docs/manuscript/

Rendered IMRAD study built from the project's NTQR machinery and the multi-LLM
persona sweep. The prose files here are **generated artifacts** — never hand-edit
them; edit the templates and rerun the renderer.

## Contents

| File | Role | Hand-edit? |
|------|------|-----------|
| `manuscript.md` | The paper (Abstract → Discussion → References) | No — generated |
| `supplemental.md` | Tie-break derivation, vote tables, scenarios, repro commands, evaluability diagnostic | No — generated |
| `README.md` | User-facing index for this folder | No — generated |
| `config.yaml` | Discovery key + paper metadata + coverage gate read by the `template/` renderer | Yes |
| `preamble.md` | Pandoc/LaTeX preamble fragment | Yes |
| `references.bib` | Bibliography; every `[@key]` must resolve here | Yes |

## Rules

- **Do not edit the generated prose.** `manuscript.md`, `supplemental.md`, and
  `README.md` are emitted by `../../scripts/manuscript/render.py`, which substitutes
  every `{{TOKEN}}` from generated JSON. Edit `../../scripts/manuscript/templates/*.tmpl`
  and the single source of truth `../../scripts/manuscript/_values.py`, then rerun:
  `.venv/bin/python scripts/manuscript/render.py`.
- **Never type a number into prose.** Numbers arrive as `{{TOKEN}}` from data so
  the manuscript can't drift. `render.py --check` is the drift gate.
- `config.yaml` is the discovery contract: the sibling `template/` repo treats any
  folder with `docs/manuscript/config.yaml` as a renderable project and reads its
  `testing:` block for the coverage gate.
- Citations are Pandoc `[@key]` only; cross-references use labels, never raw
  `\ref{}` or hardcoded numbers (see project `../../CONVENTIONS.md` if present).

## See Also

- [README.md](README.md) — folder index
- [../../README.md](../../README.md) — project overview
- [../../AGENTS.md](../../AGENTS.md) — project agent guide (render pipeline in "Key subsystems")
