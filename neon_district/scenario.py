from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class ZoneTemplate:
    id: str
    name: str
    population: int
    unrest: int
    scarcity: int
    surveillance: int
    corp_influence: int
    street_influence: int
    civic_influence: int


@dataclass(frozen=True)
class FactionTemplate:
    id: str
    name: str
    influence: int
    support: int


DEFAULT_SCENARIO = {
    "id": "default_district",
    "name": "Neon District",
    "zones": [
        ZoneTemplate(
            id="glow_market",
            name="Glow Market",
            population=14_000,
            unrest=38,
            scarcity=42,
            surveillance=45,
            corp_influence=32,
            street_influence=44,
            civic_influence=24,
        ),
        ZoneTemplate(
            id="tower_row",
            name="Tower Row",
            population=7_000,
            unrest=18,
            scarcity=20,
            surveillance=76,
            corp_influence=70,
            street_influence=10,
            civic_influence=20,
        ),
        ZoneTemplate(
            id="holo_docks",
            name="Holo Docks",
            population=11_000,
            unrest=29,
            scarcity=35,
            surveillance=36,
            corp_influence=28,
            street_influence=40,
            civic_influence=32,
        ),
        ZoneTemplate(
            id="underrail",
            name="Underrail",
            population=9_000,
            unrest=46,
            scarcity=49,
            surveillance=24,
            corp_influence=12,
            street_influence=56,
            civic_influence=32,
        ),
    ],
    "factions": [
        FactionTemplate(id="corporate_board", name="Corporate Board", influence=61, support=42),
        FactionTemplate(id="street_unions", name="Street Unions", influence=48, support=54),
        FactionTemplate(id="civic_council", name="Civic Council", influence=52, support=47),
    ],
    "resources": {
        "energy": 68,
        "jobs": 55,
        "stability": 58,
    },
}

