# AGENTS.md

## Session startup
At the start of every new session in this repo:

1. Read [README.md](/Users/agrahame/Dev/neon-district/README.md).
2. Read [docs/roadmap.md](/Users/agrahame/Dev/neon-district/docs/roadmap.md).
3. Read [docs/current-slice.md](/Users/agrahame/Dev/neon-district/docs/current-slice.md).
4. Treat `docs/current-slice.md` as the source of truth for what to do next.

Do not rely on prior chat history. Use the repository files above as project memory.

## Delivery rules
- Implement only the current slice unless the user explicitly changes priorities.
- When a slice is completed, update:
  - [docs/current-slice.md](/Users/agrahame/Dev/neon-district/docs/current-slice.md)
  - [docs/roadmap.md](/Users/agrahame/Dev/neon-district/docs/roadmap.md)
  - [README.md](/Users/agrahame/Dev/neon-district/README.md) if the milestone summary changed
- Keep slice scope tight. Do not pull in later-slice systems early unless required to complete the current slice.
- Keep public interfaces stable where possible:
  - `start_run(seed, scenario_config)`
  - `advance_day(run_id)`
  - `apply_intervention(run_id, intervention_payload)`
  - `get_world_state(run_id)`
  - `get_daily_feed(run_id, day)`

## Handoff standard
`docs/current-slice.md` must always include:
- current slice name and status
- exact implementation checklist
- acceptance criteria
- what was completed previously
- files likely to change next

If the user changes direction, update the roadmap and current-slice files in the same turn so the next session inherits the new plan.

