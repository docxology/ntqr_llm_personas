# AGENTS.md — outputs/llm/

Generated results from `../../scripts/llm/`. **Do not hand-edit.**

## Rules

- **Read-only except via the orchestrator.** To change a result, change the
  orchestrator (`trader_personas_evaluation.py` /
  `multi_llm_personas_evaluation.py`) or its prompts/scenarios in
  `_personas.py`, re-run, then verify the file on disk.
- **`cache.json` is the model's memory, not a result.** It holds raw persona
  calls keyed by `backend|model|persona|scenario`. Re-runs read it so they cost
  nothing and stay deterministic; delete it (or `--set refresh=true`) to
  re-query the model. Changing scenarios/prompts should invalidate it — the key
  includes neither, so delete it by hand when you edit `_personas.py`.
- **`label_vote_counts.json` is the composition seam.** It's the personas' votes
  in ntqr dataset format; the `scripts/ntqr/` evaluators consume it via
  `--dataset-file`. Keep its shape (`{label: {"a,a,b": count}}`) intact.
- **When citing the punchline**, quote the actual field from `comparison.json`
  and its path — not a remembered number. Results depend on the model and will
  drift if regenerated against a different backend.

## What "good" looks like

`fallback_parses` in `votes.json` should be 0 (or tiny). The unsupervised
`recovered_accuracy_unsupervised` in `comparison.json` should track
`true_accuracy` per persona — that closeness *is* the demonstration. If recovery
is far off, suspect the two-solution tie-break (see the scripts-side AGENTS.md),
not the evaluator.

For `multi_llm_personas_evaluation/`, the cross-model story is in
`summary.json`: `ranking_by_recovery_mae` (lower MAE = label-free recovery
closer to truth), and the `recovered_vs_true_scatter.png` should hug `y = x`.
A model under `failed_models` had degenerate votes — that is a real finding
about the model, not a bug to suppress.
