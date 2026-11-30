from __future__ import annotations

from typing import TYPE_CHECKING, NamedTuple

from BaseClasses import ItemClassification, Location

from . import items
from data.location_ids import LOCATIONS_BY_REGION

if TYPE_CHECKING:
    from .world import BoWorld

LOCATION_NAME_TO_ID: dict[str, int] = {
    loc_name: loc_id
    for locs in LOCATIONS_BY_REGION.values()
    for loc_name, (loc_id, _loc_type) in locs.items()
}

class BoLocation(Location):
    game = "Bo"


def create_all_locations(world: BoWorld) -> None:
    create_regular_locations(world)
    create_events(world)

def create_regular_locations(world: BoWorld) -> None:
    for region_name, locs in LOCATIONS_BY_REGION.items():
        region = world.get_region(region_name)
        for loc_name, (loc_id, loc_type) in locs.items():

            #TODO Remove locations from options

            region.locations.append(BoLocation(world.player, loc_name, loc_id, region))


def create_events(world: BoWorld) -> None:
    pass
    imperial_castle = world.get_region("imperial_castle")

    imperial_castle.add_event(
        "Imperial Castle - Boss: Sakura Shogun", "victory", location_type=BoLocation, item_type=items.BoItem
    )