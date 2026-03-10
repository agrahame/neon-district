# Neon District Roadmap

This file is the persistent roadmap for the project. It exists so a new session can recover project intent without chat history.

## Status summary
- Slice 1: Complete
- Slice 2: Next
- Slice 3: Planned
- Slice 4: Planned
- Slice 5: Planned
- Slice 6: Planned
- Slice 7: Planned
- Slice 8: Planned

## Slice 1: Bare simulation skeleton
Status: Complete

Delivered:
- Python simulation core
- Minimal local web dashboard
- Seeded runs with deterministic day advancement
- District stats, faction state, zone state, and raw event log
- Initial stable interfaces for run start, day advance, interventions, world state, and daily feed

Acceptance met:
- The sim advances predictably
- State is visible
- Runs are seedable and reproducible

## Slice 2: Player pressure levers
Status: Next

Goal:
- Add district-wide interventions:
  - surveillance level
  - public funding
  - crackdown posture
  - media pressure
- Make each lever affect zone stats and faction sentiment in visible ways
- Add a simple “what changed today” summary after each tick

Acceptance target:
- Player input clearly changes next-day outcomes
- Second-order tradeoffs start to appear

## Slice 3: Zone map and territorial state
Status: Planned

Goal:
- Add the light district map
- Show unrest, surveillance, scarcity, and faction influence per zone
- Add one targeted action by zone and one by faction

## Slice 4: Basic agents and daily decisions
Status: Planned

Goal:
- Introduce deterministic agent archetypes with simplified internals
- Start with citizens plus 2-3 power actors
- Add needs, beliefs, trust, fear, and short memory
- Run rule-based action scoring each day

## Slice 5: Information system and District Feed
Status: Planned

Goal:
- Add news, rumor, leak, and propaganda artifacts
- Make agents react to perceived information rather than only ground truth
- Generate the first real District Feed from structured events

## Slice 6: Faction conflict and power dynamics
Status: Planned

Goal:
- Deepen faction behavior through lobbying, recruitment, suppression, deal-making, and public posturing
- Add faction dashboards and relationship changes
- Resolve protests, scandals, crackdowns, and territory pressure through shared rules

## Slice 7: Named agents with LLM reasoning
Status: Planned

Goal:
- Add a very small set of named actors
- Keep deterministic sim rules in control
- Accept LLM intent only through constrained action schemas
- Surface rationale where useful

## Slice 8: Save/load and run polish
Status: Planned

Goal:
- Add local save/load
- Tighten summaries, event inspection, and onboarding clarity
- Tune for short runs of 10-20 in-game days

## Execution rules
- Each slice should introduce at most one major system.
- Do not add later-slice systems early unless the current slice requires them.
- Prefer hardcoded content over generic frameworks until Slice 5 or later.
- Keep state schemas explicit and versionable.
- Add instrumentation and debug visibility early.

