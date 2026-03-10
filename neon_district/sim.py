from __future__ import annotations

from dataclasses import asdict, dataclass, field
from random import Random
from typing import Any
from uuid import uuid4

from neon_district.scenario import DEFAULT_SCENARIO, FactionTemplate, ZoneTemplate


def clamp(value: int, minimum: int = 0, maximum: int = 100) -> int:
    return max(minimum, min(maximum, value))


@dataclass
class ZoneState:
    id: str
    name: str
    population: int
    unrest: int
    scarcity: int
    surveillance: int
    corp_influence: int
    street_influence: int
    civic_influence: int


@dataclass
class FactionState:
    id: str
    name: str
    influence: int
    support: int


@dataclass
class EventLogEntry:
    day: int
    category: str
    message: str
    zone_id: str | None = None
    faction_id: str | None = None


@dataclass
class WorldState:
    run_id: str
    seed: int
    district_name: str
    day: int
    resources: dict[str, int]
    zones: list[ZoneState]
    factions: list[FactionState]
    event_log: list[EventLogEntry] = field(default_factory=list)
    daily_summaries: list[str] = field(default_factory=list)


@dataclass
class SimulationRun:
    world: WorldState
    rng: Random
    scenario_config: dict[str, Any]


class SimulationService:
    def __init__(self) -> None:
        self._runs: dict[str, SimulationRun] = {}

    def start_run(self, seed: int, scenario_config: dict[str, Any] | None = None) -> dict[str, Any]:
        config = scenario_config or DEFAULT_SCENARIO
        run_id = uuid4().hex
        rng = Random(seed)
        world = WorldState(
            run_id=run_id,
            seed=seed,
            district_name=config["name"],
            day=0,
            resources=dict(config["resources"]),
            zones=[self._build_zone_state(zone) for zone in config["zones"]],
            factions=[self._build_faction_state(faction) for faction in config["factions"]],
            event_log=[],
            daily_summaries=["Run initialized. District systems are stable enough to observe."],
        )
        self._runs[run_id] = SimulationRun(world=world, rng=rng, scenario_config=config)
        return self.get_world_state(run_id)

    def advance_day(self, run_id: str) -> dict[str, Any]:
        run = self._get_run(run_id)
        world = run.world
        world.day += 1

        pressure = 0
        for zone in world.zones:
            scarcity_shift = run.rng.randint(-2, 3)
            unrest_shift = run.rng.randint(-3, 3)
            surveillance_shift = run.rng.randint(-1, 2)

            zone.scarcity = clamp(zone.scarcity + scarcity_shift)
            zone.unrest = clamp(zone.unrest + unrest_shift + (1 if zone.scarcity > 50 else 0))
            zone.surveillance = clamp(zone.surveillance + surveillance_shift)

            tension = zone.unrest + zone.scarcity - zone.surveillance // 2
            pressure += tension

            if tension > 70:
                world.event_log.append(
                    EventLogEntry(
                        day=world.day,
                        category="zone",
                        zone_id=zone.id,
                        message=f"{zone.name} flares with street tension as scarcity outpaces security.",
                    )
                )
            elif tension < 35:
                world.event_log.append(
                    EventLogEntry(
                        day=world.day,
                        category="zone",
                        zone_id=zone.id,
                        message=f"{zone.name} posts a calm cycle with fewer disruptions than expected.",
                    )
                )

        for faction in world.factions:
            faction_delta = run.rng.randint(-2, 2)
            support_drift = run.rng.randint(-2, 2)

            if faction.id == "corporate_board":
                faction.influence = clamp(faction.influence + faction_delta + (1 if world.resources["jobs"] > 55 else -1))
            elif faction.id == "street_unions":
                faction.support = clamp(faction.support + support_drift + (1 if pressure / len(world.zones) > 45 else 0))
            else:
                faction.influence = clamp(faction.influence + faction_delta + (1 if world.resources["stability"] > 55 else -1))

            faction.support = clamp(faction.support + support_drift)

        world.resources["energy"] = clamp(world.resources["energy"] + run.rng.randint(-2, 2))
        world.resources["jobs"] = clamp(world.resources["jobs"] + run.rng.randint(-1, 2))
        world.resources["stability"] = clamp(
            int(
                (
                    sum(100 - zone.unrest for zone in world.zones) / len(world.zones)
                    + sum(faction.support for faction in world.factions) / len(world.factions)
                )
                / 2
            )
        )

        summary = (
            f"Day {world.day}: stability {world.resources['stability']}, "
            f"jobs {world.resources['jobs']}, energy {world.resources['energy']}."
        )
        world.daily_summaries.append(summary)
        world.event_log.append(
            EventLogEntry(
                day=world.day,
                category="system",
                message=summary,
            )
        )
        return self.get_world_state(run_id)

    def apply_intervention(self, run_id: str, intervention_payload: dict[str, Any]) -> dict[str, Any]:
        self._get_run(run_id)
        return {
            "run_id": run_id,
            "accepted": False,
            "message": "Interventions begin in Slice 2. The interface is reserved now for stability.",
            "payload": intervention_payload,
        }

    def get_world_state(self, run_id: str) -> dict[str, Any]:
        run = self._get_run(run_id)
        return self._serialize_world(run.world)

    def get_daily_feed(self, run_id: str, day: int) -> dict[str, Any]:
        run = self._get_run(run_id)
        entries = [entry for entry in run.world.event_log if entry.day == day]
        return {
            "run_id": run_id,
            "day": day,
            "items": [asdict(entry) for entry in entries],
        }

    def _get_run(self, run_id: str) -> SimulationRun:
        if run_id not in self._runs:
            raise KeyError(f"Unknown run: {run_id}")
        return self._runs[run_id]

    @staticmethod
    def _build_zone_state(zone: ZoneTemplate) -> ZoneState:
        return ZoneState(**asdict(zone))

    @staticmethod
    def _build_faction_state(faction: FactionTemplate) -> FactionState:
        return FactionState(**asdict(faction))

    @staticmethod
    def _serialize_world(world: WorldState) -> dict[str, Any]:
        return {
            "run_id": world.run_id,
            "seed": world.seed,
            "district_name": world.district_name,
            "day": world.day,
            "resources": dict(world.resources),
            "zones": [asdict(zone) for zone in world.zones],
            "factions": [asdict(faction) for faction in world.factions],
            "event_log": [asdict(entry) for entry in world.event_log],
            "daily_summaries": list(world.daily_summaries),
        }

