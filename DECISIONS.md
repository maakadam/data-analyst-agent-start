# Decisions

Design rules with their reasons, grouped by component. Updated in the same PR as the change.

## Scope
- **This repo only orchestrates.** Improvements to the cleaning agent and the EDA workflow go in their own repos and PRs. Example: the cleaning agent's `*_outlier` columns suit cleaning on its own, but EDA analyses them as data.

## Routing
- **Cleaning succeeded means `data_cleaned` is not None.** The cleaning agent sets it to None when every retry fails, and its own getter uses the same check. The error key changes with it, so one check is enough.

## Tests
- **The smoke test covers the graph shape and the PII stop.** Without a model, the cleaning agent fails, so nothing past the guardrail runs. A fake model could get further, but it would take more code than the orchestrator itself. The full pipeline is checked by running `example_usage.py`.

## Docs
- **The diagram is committed in `docs/`.** `.gitignore` ignores only `/graph.png`, the copy `example_usage.py` writes on every run, so the committed one changes only when we copy it on purpose.
