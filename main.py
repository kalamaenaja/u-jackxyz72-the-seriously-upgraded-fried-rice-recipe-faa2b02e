#!/usr/bin/env python3
"""The Seriously Upgraded Fried Rice Recipe — make.fun bounty entry.

Running this program writes one complete fried rice recipe (a single line)
to /output/entry.txt and prints it to stdout.
"""

import os

RECIPE = (
    "SMOKY GOCHUJANG-BUTTER FRIED RICE: 2 cups cold day-old rice. "
    "Sauce: 1 tbsp gochujang, 1 tbsp light soy, 1 tsp dark soy, 1 tsp honey, "
    "1 tsp rice vinegar, 1 tsp sesame oil. "
    "Protein: 150g diced chicken thigh. Veg: 80g sweetcorn, 60g peas. Egg: 2 eggs. "
    "Aromatics: 3 garlic cloves, 1 tbsp ginger, 1 chilli, spring onions. | "
    "Heat wok 2 min on high till smoking; fry chicken in 1 tbsp oil 3 min, set aside. "
    "Brown 1 tbsp butter, 30 sec; fry garlic, ginger, chilli 20 sec. "
    "Add rice, press flat, leave 90 sec to char; toss, repeat. "
    "Push aside, scramble eggs 40 sec, mix in. "
    "Pour sauce round the edges; toss 1 min on high. "
    "Fold in corn, peas, chicken; toss 30 sec. "
    "Rest 1 min; add spring onions. | "
    "Variations: (1) prawns + lime zest for chicken; "
    "(2) 1 tbsp miso + 1 tsp sriracha for gochujang. | "
    "Tips: (1) cold day-old rice only, warm rice steams and clumps. "
    "(2) Let rice sit flat to crisp and smoke, don't stir non-stop. "
    "(3) Sauce round the edges, never on top, so it caramelises, not soaks."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(RECIPE + "\n")
    print(RECIPE)


if __name__ == "__main__":
    main()
