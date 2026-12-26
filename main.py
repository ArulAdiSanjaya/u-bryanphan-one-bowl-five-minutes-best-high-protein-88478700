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
