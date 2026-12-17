#!/usr/bin/env python3
"""The Perfect Iced Matcha Latte in Grams.

Short, simple, do-it-yourself, everything weighed:
ceremonial matcha, water, milk, sweetener, with
plain whisking and layering steps and one sharp
ratio tip. The numbers are the recipe -- 4 g of
matcha to 40 g of warm water whisks into a paste
that never clumps, 150 g of cold milk keeps the
tea forward instead of milky, and 10 g of syrup
sweetens without flattening the grass. The tip
that earns its place: cold milk, never room
temperature, because warm milk melts the ice,
thins the layer, and turns the first sip grey.
"""

import os

# Revision: paste ratio first so it never clumps;
# cold-milk tip kept as the one sharp instruction.


def recipe():
    # Grams first, steps plain, one temperature tip
    # that changes the drink, all in a short card.
    text = (
        "Iced matcha latte, in grams: whisk 4 g ceremonial "
        "matcha with 40 g water at 75 C into a smooth paste. "
        "Stir in 10 g syrup. Fill a glass with 120 g ice, "
        "pour in 150 g cold milk, then float the matcha "
        "over the top in a slow spiral. Tip: milk straight "
        "from the fridge, never room temperature -- cold "
        "milk keeps the layers sharp and the first sip "
        "green, warm milk melts the ice and greys it."
    )
    return text


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w") as f:
        f.write(recipe() + "\n")
    print(recipe())


if __name__ == "__main__":
    main()
