from __future__ import annotations

from typing import TYPE_CHECKING

from data.logic import ENTRANCE_RULES, LOCATION_RULES
from rule_builder.rules import Has

if TYPE_CHECKING:
    from .world import BoWorld

HAS_STAFF = Has("equinox_staff")

def set_all_rules(world: BoWorld) -> None:
    set_all_entrance_rules(world)
    set_all_location_rules(world)
    set_completion_condition(world)

def set_all_entrance_rules(world: BoWorld) -> None:
    for entrance_name, rule in ENTRANCE_RULES.items():
        world.set_rule(world.get_entrance(entrance_name), rule)
    

def set_all_location_rules(world: BoWorld) -> None:
    for location in world.get_locations():
        rule = LOCATION_RULES.get(location.name)
        if rule is not None:
            world.set_rule(location, rule)


def set_completion_condition(world: BoWorld) -> None:
    pass
