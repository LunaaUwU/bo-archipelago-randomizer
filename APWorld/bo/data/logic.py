from rule_builder.rules import Has, HasAll, HasAny, Rule
from items import Skill

ENTRANCE_RULES: dict[str, Rule] = {
    "cbf_to_uc": Has(Skill.BAMBOO_BAT),
    "cbf_to_sb": Has(Skill.LOTUS_DASH) | (HasAll(Skill.KABUTO_WINGS, Skill.ICE_PICKS)),
    "sb_to_sc": Has(Skill.BAMBOO_BAT) & (HasAny(Skill.LOTUS_DASH, Skill.KABUTO_WINGS)),
    "mf_to_kb": HasAll(Skill.BAMBOO_BAT, Skill.TSUKI_DASH, Skill.MOCHI_MALLET, Skill.LOTUS_DASH, Skill.GRAPPLING_GUN),
    "mm_to_ic": HasAll(Skill.LOTUS_DASH, Skill.BAMBOO_BAT, Skill.KABUTO_WINGS, Skill.MOCHI_MALLET),
    "sc_to_ic": HasAll(Skill.LOTUS_DASH, Skill.KABUTO_WINGS, Skill.MOCHI_MALLET, Skill.GRAPPLING_GUN, Skill.ICE_PICKS)
}

LOCATION_RULES: dict[str, Rule] = {
    "": Has(Skill.BAMBOO_BAT)
}