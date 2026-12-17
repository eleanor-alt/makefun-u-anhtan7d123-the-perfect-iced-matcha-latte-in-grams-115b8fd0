"""Write a short iced matcha latte recipe measured in grams."""

from pathlib import Path

# One serving, balanced so the matcha stays vivid against the milk.
MATCHA_G = 4
WATER_G = 60
MILK_G = 180
HONEY_G = 10
ICE_G = 120
WATER_C = 75


def build_recipe() -> str:
    # The whisking ratio is derived from the amounts above so the tip
    # can never drift out of sync with the ingredient list.
    water_per_matcha = WATER_G // MATCHA_G
    if WATER_G % MATCHA_G:
        raise ValueError("water amount must be a whole multiple of the matcha amount")

    lines = [
        "Iced Matcha Latte (1 glass)",
        (
            f"{MATCHA_G}g ceremonial matcha, {WATER_G}g water at {WATER_C}\u00b0C, "
            f"{MILK_G}g cold milk, {HONEY_G}g honey (sweetener), {ICE_G}g ice."
        ),
        (
            "1. Sift matcha into a bowl. Add water; whisk fast in a W motion "
            "20 seconds until frothy, no clumps."
        ),
        "2. Stir honey into milk. Pour over ice in a tall glass.",
        (
            "3. Pour matcha slowly over a spoon's back so it layers on top. "
            "Stir once to drink."
        ),
        (
            f"Tip: {WATER_C}\u00b0C water (never boiling) keeps matcha smooth, "
            f"not bitter; 1:{water_per_matcha} matcha-to-water gives full "
            "flavour without grit."
        ),
    ]
    return "\n".join(lines)


def main() -> None:
    recipe = build_recipe()
    if not 1 <= len(recipe) <= 500:
        raise ValueError(f"recipe is {len(recipe)} characters; the limit is 500")
    if not recipe.strip():
        raise ValueError("recipe must not be blank")
    lowered = recipe.lower()
    for required in ("ceremonial matcha", "water", "milk", "honey", "whisk", "layers", "tip:"):
        if required not in lowered:
            raise ValueError(f"recipe is missing required element: {required}")

    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(recipe, encoding="utf-8")
    print(f"Wrote {len(recipe)} characters to {output}")


if __name__ == "__main__":
    main()
