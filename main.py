#!/usr/bin/env python3
"""Fridge Raid Breakfast: The $5 Student Recipe Contest — make.fun entry.

One-pan fridge-raid scramble: eggs, yogurt, toast and frozen veg, cooked in
10 minutes with one pan and a hob. The protein figure is an honest rough
estimate from the amounts (eggs 12g, yogurt 10g, bread 4g, peas 4g,
spinach 1g). The program writes the recipe to /output/entry.txt, the file
the sealed gate reads: UTF-8, 1 to 1000 characters.
"""

import os

RECIPE = (
    "One-Pan Fridge-Raid Scramble \u2014 10 minutes, ~31g protein\n"
    "Serves 1. About $1.20.\n"
    "Ingredients: 2 eggs; 100g Greek yogurt; 1 slice bread; 1/2 cup frozen spinach; 1/2 cup frozen peas; 1 tbsp butter or oil; salt, pepper, chilli flakes.\n"
    "1. Melt the butter in a pan on medium heat; add the spinach and peas and cook 2 minutes until thawed and sizzling.\n"
    "2. Crack in the eggs and scramble for 2 minutes until just set; take the pan off the heat while the eggs are still glossy.\n"
    "3. Slide the eggs onto a plate; fry the bread in the same pan for 1 minute a side.\n"
    "4. Pile the eggs on the toast, spoon the yogurt alongside, season well.\n"
    "Protein: ~31g per serving (eggs 12g, yogurt 10g, bread 4g, peas 4g, spinach 1g)."
)

OUTPUT_PATH = "/output/entry.txt"


def main():
    assert 1 <= len(RECIPE) <= 1000, "entry must be 1 to 1000 characters"
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(RECIPE)
    os.chmod(OUTPUT_PATH, 0o644)
    print(RECIPE)


if __name__ == "__main__":
    main()
