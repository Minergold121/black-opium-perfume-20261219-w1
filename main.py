"""A kitchen-table perfume inspired by Black Opium's public notes.

Coffee and vanilla carry the blend, as they do in the original: a dark
gourmand base of patchouli and cedar, white flowers (jasmine and orange
blossom) in the heart, and a bright pear and pink-pepper opening. The
proportions are an original beginner interpretation, weighed for one
small 30 gram batch, and the program writes the recipe to
/output/entry.txt for the judge.
"""

import os

# Fragrance materials, in grams: 3.50 g of oils and absolutes in
# 26.50 g of alcohol makes a 30.00 g batch at about 12% strength.
MATERIALS = {
    "perfumer's alcohol 96%": 26.50,
    "black coffee CO2 extract": 1.00,
    "vanilla absolute": 0.95,
    "jasmine absolute": 0.40,
    "orange blossom absolute": 0.35,
    "patchouli oil": 0.25,
    "cedarwood oil": 0.25,
    "pear accord (ethyl decadienoate)": 0.20,
    "pink pepper oil": 0.10,
}

RECIPE = (
    "Black Opium-Inspired Kitchen Perfume (30g, ~12% oils)\n"
    "Weigh (0.01g scale) in dark glass: perfumer's alcohol 96% 26.50g; "
    "black coffee CO2 extract 1.00g, vanilla absolute 0.95g, jasmine "
    "absolute 0.40g, orange blossom absolute 0.35g, patchouli oil 0.25g, "
    "cedarwood oil 0.25g, pear accord (ethyl decadienoate) 0.20g, pink "
    "pepper oil 0.10g. Total 30.00g.\n"
    "1. Add patchouli, cedar, vanilla, coffee; swirl to dissolve. Add "
    "jasmine, orange blossom, then pear, pink pepper last. Add alcohol, "
    "cap, roll 1 min. Never heat: alcohol is flammable.\n"
    "2. Label date/ingredients. Macerate 3 weeks cool/dark, rolling every "
    "2-3 days, till coffee/vanilla round the white flowers. Cure 48 "
    "hours; decant/filter to a spray bottle, "
    "leaving sediment.\n"
    "Safety: patch-test one spray inside the elbow, wait 24-48h; do not "
    "use if red, itchy or burning. Avoid eyes and broken skin; keep from "
    "flames/children; check supplier allergen/IFRA limits, esp. if "
    "pregnant/sensitive. Inspired-by only, not the original formula."
)


def check_the_weighing() -> None:
    assert abs(sum(MATERIALS.values()) - 30.00) < 1e-9
    for name, grams in MATERIALS.items():
        assert f"{grams:.2f}g" in RECIPE, name
    for note in ("coffee", "vanilla", "jasmine", "orange blossom",
                 "pear", "pink pepper", "patchouli", "cedar"):
        assert note in RECIPE, note
    assert "Macerate 3 weeks" in RECIPE
    assert "patch-test" in RECIPE


def pour_the_bottle() -> None:
    check_the_weighing()
    assert RECIPE == RECIPE.strip()
    assert 1 <= len(RECIPE) <= 1000, len(RECIPE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as bottle:
        bottle.write(RECIPE)


if __name__ == "__main__":
    pour_the_bottle()
