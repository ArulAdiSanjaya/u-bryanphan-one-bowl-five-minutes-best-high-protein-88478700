#!/usr/bin/env python3
"""Write the one-bowl, five-minute high-protein snack recipe to entry.txt.

Stdlib only, no network, deterministic: the same recipe every run.
The bowl is built for flavour first: chocolate-peanut Greek yogurt
(about 25 g protein from 250 g yogurt, plus peanut butter, granola
and peanuts for roughly 30 g total), banana for sweetness, and a
granola / crushed-peanut / flaky-salt finish for crunch and contrast.
Everything is whisked and folded in a single bowl, no cooking, so it
is genuinely ready in about three minutes from everyday ingredients.
"""

import os
import re

LINE = (
    "Whisk 250g Greek yogurt, 1 tbsp peanut butter, 1 tsp honey, cocoa, "
    "cinnamon in one bowl; fold in banana, top granola, crushed peanuts, "
    "flaky salt: sweet-salty, ~30g protein, 3 min."
)


def validate(line: str) -> None:
    """Guard the brief: one line, at most 180 chars, on-subject recipe."""
    assert "\n" not in line and "\r" not in line, "entry must be one line"
    assert 1 <= len(line) <= 180, f"entry is {len(line)} chars, limit is 180"
    assert line.strip() == line and line, "entry must be non-empty, no edge spaces"
    assert not (line[0] in "\"'" and line[-1] in "\"'"), "no wrapping quotes"
    # One bowl, five minutes or less, high protein, everyday ingredients.
    assert "one bowl" in line, "must be a one-bowl recipe"
    assert "3 min" in line, "must state a time within five minutes"
    assert "~30g protein" in line, "must state a plausible protein amount"
    assert "250g Greek yogurt" in line and "1 tbsp peanut butter" in line, (
        "specific quantities for the protein sources"
    )
    for word in ("banana", "granola", "flaky salt"):
        assert word in line, f"missing everyday ingredient: {word}"
    # Revision pass: pin the claims numerically, not just as substrings,
    # so a future edit cannot quietly weaken the recipe below the brief.
    assert line.isascii(), "plain ASCII, so the 180-char count is exact"
    assert "  " not in line and line.endswith("."), "clean single sentence"
    protein = re.search(r"~(\d+)g protein", line)
    assert protein and int(protein.group(1)) >= 25, "genuinely high protein"
    minutes = re.search(r"(\d+) min\.$", line)
    assert minutes and int(minutes.group(1)) <= 5, "within five minutes"
    # No cooking step may sneak in: whisking/folding/topping is what
    # makes the three-minute, one-bowl promise true.
    for verb in ("bake", "boil", "fry", "microwave", "simmer", "roast"):
        assert verb not in line.lower(), f"no-cook bowl, found: {verb}"
    # Flavour finish must stay: sweet, salty and crunchy in one bowl.
    for word in ("honey", "cocoa", "cinnamon", "crushed peanuts"):
        assert word in line, f"missing flavour element: {word}"
    # Order matters for a no-cook bowl: whisk the base first, fold the
    # banana in, and only then top — reversing it would crush the
    # granola and lose the crunch the recipe promises.
    assert line.index("Whisk") < line.index("fold in banana") < line.index("top granola"), (
        "whisk, then fold, then top"
    )
    # Portion sanity: the yogurt base must stay a plausible single
    # serving (enough for the protein claim, not a family tub), and
    # the honey must stay a teaspoon-level sweetener so the bowl
    # reads as a high-protein snack, not dessert in disguise.
    yogurt = re.search(r"(\d+)g Greek yogurt", line)
    assert yogurt and 200 <= int(yogurt.group(1)) <= 300, "single-serving base"
    honey = re.search(r"(\d+) tsp honey", line)
    assert honey and int(honey.group(1)) <= 2, "honey sweetens, it does not dominate"
    # Exactly one bowl and one protein claim, with the sweet-salty
    # contrast named — duplicates would make the brief ambiguous.
    assert line.count("one bowl") == 1 and line.count("protein") == 1
    assert "sweet-salty" in line, "name the flavour contrast"


def main() -> None:
    validate(LINE)

    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
        with open(path, "w", encoding="utf-8") as f:
            f.write(LINE + "\n")
    except OSError:
        os.makedirs("output", exist_ok=True)
        path = os.path.join("output", "entry.txt")
        with open(path, "w", encoding="utf-8") as f:
            f.write(LINE + "\n")

    print(LINE)


if __name__ == "__main__":
    main()
