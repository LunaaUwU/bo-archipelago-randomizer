from rule_builder.rules import Has, HasAll, HasAny, Rule
from enum import StrEnum

class Skill(StrEnum):
    LOTUS_DASH = "Skill - Lotus Dash"
    BAMBOO_BAT = "Skill - Bamboo Bat"
    GRAPPLING_GUN = "Skill - Grappling Gun"
    KABUTO_WINGS = "Skill - Kabuto Wings"
    TSUKI_DASH = "Skill - Tsuki Dash"
    MOCHI_MALLET = "Skill - Mochi Mallet"
    ICE_PICKS = "Skill - Ice Picks"

ENTRANCE_RULES: dict[str, Rule] ={
    "cbf_to_uc": Has(Skill.BAMBOO_BAT),
    "cbf_to_sb": Has(Skill.LOTUS_DASH) | (Has(Skill.KABUTO_WINGS) & Has(Skill.ICE_PICKS)),
    "sb_to_sc": Has(Skill.BAMBOO_BAT) & (Has(Skill.LOTUS_DASH) | Has(Skill.KABUTO_WINGS)),
    "mf_to_kb": HasAll(Skill.BAMBOO_BAT, Skill.TSUKI_DASH, Skill.MOCHI_MALLET, Skill.LOTUS_DASH, Skill.GRAPPLING_GUN),
    "mm_to_ic": HasAll(Skill.LOTUS_DASH, Skill.BAMBOO_BAT, Skill.KABUTO_WINGS, Skill.MOCHI_MALLET),
    "sc_to_ic": HasAll(Skill.LOTUS_DASH, Skill.KABUTO_WINGS, Skill.MOCHI_MALLET, Skill.GRAPPLING_GUN, Skill.ICE_PICKS)
}