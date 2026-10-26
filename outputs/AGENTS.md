# AGENTS.md — outputs/

Generated results from `../scripts/`. **Do not hand-edit.**

## Rules

- **Read-only for agents, except via the orchestrators.** To change what's
  here, change the script that produces it and re-run, then verify the file on
  disk. Editing a result by hand makes `outputs/` lie about what the code does.
- **Safe to delete and regenerate.** `.venv/bin/python scripts/run_all.py`
  rebuilds every offline category; add `--include llm` (or `--all`) to re-run
  the Ollama sweep. Nothing here is a source of truth.
- **Layout is `outputs/<category>/<script_stem>/`.** Categories mirror
  `scripts/` (`ntqr/`, `baselines/`, `llm/`, `sim/`, `validation/`). The
  per-script folders are created at runtime; the `.gitkeep` files keep the
  category folders present in a fresh clone.
- **Some categories carry their own state.** `llm/` results include a
  `cache.json` of model responses (not a result — see `outputs/llm/AGENTS.md`)
  and a `label_vote_counts.json` that other orchestrators consume via
  `--dataset-file`.
- **When citing a result** (in a PR, a report, an ISA), quote the actual JSON
  field and its file path — not a remembered number.

## Reading a result file

JSON results have shape `{"generated_at": <iso8601>, "result": <payload>}`.
Exact algebraic values are objects `{"exact": "<sympy str>", "float": <double>}`
because the NTQR evaluators return SymPy rationals/expressions, not plain
floats.
