[![make.fun · u-bryanphan-one-bowl-five-minutes-best-high-protein-88478700](https://make.fun/badge/u-bryanphan-one-bowl-five-minutes-best-high-protein-88478700.svg)](https://make.fun/bounty/u-bryanphan-one-bowl-five-minutes-best-high-protein-88478700?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-one-bowl-five-minutes-best-high-protein-88478700)
[![rank](https://make.fun/badge/u-bryanphan-one-bowl-five-minutes-best-high-protein-88478700/ArulAdiSanjaya/u-bryanphan-one-bowl-five-minutes-best-high-protein-88478700/rank.svg)](https://make.fun/bounty/u-bryanphan-one-bowl-five-minutes-best-high-protein-88478700/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-one-bowl-five-minutes-best-high-protein-88478700)
[![reward](https://make.fun/badge/u-bryanphan-one-bowl-five-minutes-best-high-protein-88478700/ArulAdiSanjaya/u-bryanphan-one-bowl-five-minutes-best-high-protein-88478700/reward.svg)](https://make.fun/bounty/u-bryanphan-one-bowl-five-minutes-best-high-protein-88478700?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-one-bowl-five-minutes-best-high-protein-88478700)

# One Bowl, Five Minutes: Best High-Protein Snack

An entry for the make.fun bounty
[u-bryanphan-one-bowl-five-minutes-best-high-protein-88478700](https://make.fun/bounty/u-bryanphan-one-bowl-five-minutes-best-high-protein-88478700?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-one-bowl-five-minutes-best-high-protein-88478700):
one vivid plain-text recipe, maximum 180 characters, for the best
5-minute high-protein snack bowl from simple everyday ingredients.

The entry text (180 characters):

> Whisk 250g Greek yogurt, 1 tbsp peanut butter, 1 tsp honey, cocoa, cinnamon in one bowl; fold in banana, top granola, crushed peanuts, flaky salt: sweet-salty, ~30g protein, 3 min.

Drafts, ranking against the brief, and the revision pass are in
[`notes/drafts.md`](notes/drafts.md).

## Run

Stdlib-only Python 3, no network, deterministic:

```sh
python3 main.py
```

It prints the recipe and writes it to `/output/entry.txt` (falling back
to `output/entry.txt` if `/output` is not writable), asserting one
line, at most 180 characters, no leading/trailing spaces, no wrapping
quotes, and the brief's constraints: one bowl, three minutes, ~30g
protein, specific quantities, everyday ingredients.

## License

MIT — see `LICENSE`.
