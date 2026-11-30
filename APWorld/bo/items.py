from __future__ import annotations

from typing import TYPE_CHECKING

from BaseClasses import Item, ItemClassification

from data.item_ids import ITEMS

if TYPE_CHECKING:
    from .world import BoWorld

class BoItem(Item):
    game = "Bo"

def get_random_filler_item_name(world: BoWorld) -> str:
    random_id = world.random.randint(2, 4)
    # returns the name of the ITEMS dictionary with a given ID
    name = next(
        (name for name, data in ITEMS.items() if data[0] == random_id),
        "Fox Fire - 30",
    )
    return name

def create_item_with_correct_classification(world: BoWorld, name: str) -> BoItem:
    return BoItem(name, ITEMS[name][1], ITEMS[name][0], world.player)

def create_all_items(world: BoWorld) -> None:
    # runs world.create_item for each item, and it runs the number of times its count number is
    itempool = [world.create_item(name) for name, (_, _, count) in ITEMS.items() for _ in range(count)]

    number_of_items = len(itempool)

    number_of_unfilled_locations = len(world.multiworld.get_unfilled_locations(world.player))

    needed_number_of_filler_items = number_of_unfilled_locations - number_of_items

    itempool += [world.create_filler() for _ in range(needed_number_of_filler_items)]

    world.multiworld.itempool += itempool