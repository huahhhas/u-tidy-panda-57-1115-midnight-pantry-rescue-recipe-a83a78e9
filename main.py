#!/usr/bin/env python3
"""Midnight Pantry Rescue Recipe Cards: writes one recipe card to /output/entry.txt."""
import os
import sys

ENTRY = """MIDNIGHT PEANUT NOODLES, CRISPY EGG (1 bowl, 12 min)
Need: 100g spaghetti/any noodles, 80g frozen peas or sweetcorn, 1 egg, 1 tsp oil.
Sauce: 2 tbsp peanut butter, 1 tbsp soy sauce, 2 tsp vinegar/lemon juice, 1 tsp sugar, 1 tsp chilli flakes, 1/2 tsp garlic powder.
1. Boil noodles in 1.5 litres water + 1 tsp salt, 1 min less than packet time; add peas for last 2 min.
2. Meanwhile whisk sauce in your eating bowl. Fry egg in oil, medium heat, 2-3 min: crisp edges, runny yolk.
3. Stir 4 tbsp hot noodle water into sauce until glossy like thin yoghurt; save 1/2 cup more, then drain.
4. Tip noodles and peas into sauce; toss 30 seconds, loosening with 1-2 tbsp saved water until strands shine, not swim.
5. Egg on top; break yolk, extra chilli, 1 tbsp crushed peanuts if open.
Pro tip: add the water 1 tbsp at a time — peanut butter seizes stiff, then suddenly turns silky; don't add oil. No peanut butter? 2 tbsp tahini + extra 1/2 tsp sugar."""


def main() -> None:
    # Gate guard: card must run 600-950 characters, hard cap 1000 (incl. newline).
    assert 600 <= len(ENTRY) + 1 <= 950, len(ENTRY) + 1
    out = sys.argv[1] if len(sys.argv) > 1 else os.environ.get("ENTRY_OUT", "/output/entry.txt")
    parent = os.path.dirname(out)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(out, "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
