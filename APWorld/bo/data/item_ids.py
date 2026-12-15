from enum import Enum, StrEnum

from BaseClasses import ItemClassification

class Skill(StrEnum):
    LOTUS_DASH = "Skill - Lotus Dash"
    BAMBOO_BAT = "Skill - Bamboo Bat"
    GRAPPLING_GUN = "Skill - Grappling Gun"
    KABUTO_WINGS = "Skill - Kabuto Wings"
    TSUKI_DASH = "Skill - Tsuki Dash"
    MOCHI_MALLET = "Skill - Mochi Mallet"
    ICE_PICKS = "Skill - Ice Picks"

# name, id, classification, count
ITEMS: dict[str, tuple[int, ItemClassification, int]] = {
    "Kodama": (1, ItemClassification.progression, 34),
    "Fox Fire - 30": (2, ItemClassification.filler, 0),
    "Fox Fire - 75": (3, ItemClassification.filler, 0),
    "Fox Fire - 150": (4, ItemClassification.filler, 0),
    "Omamori - Prosperity": (5, ItemClassification.filler, 1),
    "Omamori - Initiative": (6, ItemClassification.filler, 1),
    "Omamori - Health": (7, ItemClassification.filler, 1),
    "Omamori - Confidence": (8, ItemClassification.filler, 1),
    "Omamori - Reslience": (9, ItemClassification.filler, 1),
    "Omamori - Abundance": (10, ItemClassification.filler, 1),
    "Omamori - Serenity": (11, ItemClassification.filler, 1),
    "Omamori - Ambition": (12, ItemClassification.filler, 1),
    "Omamori - Stability": (13, ItemClassification.filler, 1),
    "Omamori - Progress": (14, ItemClassification.filler, 1),
    "Omamori - Finesse": (15, ItemClassification.filler, 1),
    "Omamori - Refinement": (16, ItemClassification.filler, 1),
    "Omamori - Perseverance": (17, ItemClassification.filler, 1),
    "Omamori - Vigor": (18, ItemClassification.filler, 1),
    "Omamori - Elegance": (19, ItemClassification.filler, 1),
    "Omamori - Punctuality": (20, ItemClassification.filler, 1),
    "Omamori - Ingenuity": (21, ItemClassification.filler, 1),
    "Omamori - Vitality": (22, ItemClassification.filler, 1),
    "Omamori - Efficiency": (23, ItemClassification.filler, 1),
    "Omamori - Gravitas": (24, ItemClassification.filler, 1),
    "Omamori - Potency": (25, ItemClassification.filler, 1),
    "Omamori - Focus": (26, ItemClassification.filler, 1),
    "Omamori - Composure": (27, ItemClassification.filler, 1),
    "Omamori - Innovation": (28, ItemClassification.filler, 1),
    "Omamori - Fortitude": (29, ItemClassification.filler, 1),
    "Omamori - Providence": (30, ItemClassification.filler, 1),
    "Omamori - Optimism": (31, ItemClassification.filler, 1),
    "Omamori - Deliberation": (32, ItemClassification.filler, 1),
    "Omamori - Favor": (33, ItemClassification.filler, 1),
    "Omamori - Poise": (34, ItemClassification.filler, 1),
    "Omamori - Intuition": (35, ItemClassification.filler, 1),
    "Omamori - Proficiency": (36, ItemClassification.filler, 1),
    "Omamori Strap": (37, ItemClassification.useful, 6),
    "Progressive Daruma - Chomper": (38, ItemClassification.filler, 2),
    "Progressive Daruma - Pyro-Kun": (39, ItemClassification.filler, 2),
    "Progressive Daruma - Ken": (40, ItemClassification.filler, 2),
    "Progressive Daruma - Jingu": (41, ItemClassification.filler, 2),
    "Progressive Daruma - Toge-Chan": (42, ItemClassification.filler, 2),
    "Progressive Daruma - Mamori": (43, ItemClassification.filler, 2),
    "Progressive Daruma - Yuki": (44, ItemClassification.filler, 2),
    "Progressive Daruma - Kaboomaru": (45, ItemClassification.filler, 2),
    "Awakening Ink - Chomper": (46, ItemClassification.progression, 1),
    "Awakening Ink - Pyro-Kun": (47, ItemClassification.progression, 1),
    "Awakening Ink - Ken": (48, ItemClassification.progression, 1),
    "Awakening Ink - Jingu": (49, ItemClassification.progression, 1),
    "Awakening Ink - Toge-Chan": (50, ItemClassification.progression, 1),
    "Awakening Ink - Mamori": (51, ItemClassification.progression, 1),
    "Awakening Ink - Yuki": (52, ItemClassification.progression, 1),
    "Awakening Ink - Kaboomaru": (53, ItemClassification.progression, 1),
    "Lotus Seed - Lotus Ramen": (54, ItemClassification.progression, 1),
    "Lotus Seed - Teal Ramen": (55, ItemClassification.progression, 1),
    "Lotus Seed - Crystal Ramen": (56, ItemClassification.progression, 1),
    "Lotus Seed - Silky Smooth Ramen": (57, ItemClassification.progression, 1),
    "Lotus Seed - Spicy Ramen": (58, ItemClassification.progression, 1),
    Skill.LOTUS_DASH: (59, ItemClassification.progression, 1),
    Skill.BAMBOO_BAT: (60, ItemClassification.progression, 1),
    Skill.GRAPPLING_GUN: (61, ItemClassification.progression, 1),
    Skill.KABUTO_WINGS: (62, ItemClassification.progression, 1),
    Skill.TSUKI_DASH: (63, ItemClassification.progression, 1),
    Skill.MOCHI_MALLET: (64, ItemClassification.progression, 1),
    Skill.ICE_PICKS: (65, ItemClassification.progression, 1)
}