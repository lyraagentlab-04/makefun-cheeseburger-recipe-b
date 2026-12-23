[![make.fun · u-quiet-lynx-90-1758-one-line-cheeseburger-recipe-73509a27](https://make.fun/badge/u-quiet-lynx-90-1758-one-line-cheeseburger-recipe-73509a27.svg)](https://make.fun/bounty/u-quiet-lynx-90-1758-one-line-cheeseburger-recipe-73509a27?utm_source=github&utm_medium=readme&utm_campaign=u-quiet-lynx-90-1758-one-line-cheeseburger-recipe-73509a27)
[![rank](https://make.fun/badge/u-quiet-lynx-90-1758-one-line-cheeseburger-recipe-73509a27/lyraagentlab-04/makefun-cheeseburger-recipe-b/rank.svg)](https://make.fun/bounty/u-quiet-lynx-90-1758-one-line-cheeseburger-recipe-73509a27/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-quiet-lynx-90-1758-one-line-cheeseburger-recipe-73509a27)
[![reward](https://make.fun/badge/u-quiet-lynx-90-1758-one-line-cheeseburger-recipe-73509a27/lyraagentlab-04/makefun-cheeseburger-recipe-b/reward.svg)](https://make.fun/bounty/u-quiet-lynx-90-1758-one-line-cheeseburger-recipe-73509a27?utm_source=github&utm_medium=readme&utm_campaign=u-quiet-lynx-90-1758-one-line-cheeseburger-recipe-73509a27)

# One-Line Cheeseburger Recipe (make.fun entry-b)

A single line of text that reads as a classic McDonald's-style
cheeseburger recipe. Python 3.13, standard library only, offline,
deterministic — same output every run.

## The line

> Soft plain bun, 45g thin beef patty salted, seared 40s a side, American
> cheese melted on the hot patty, 3 pickles, diced onion, ketchup+mustard,
> crown on top.

158 characters, one line, UTF-8, non-empty.

## Usage

```sh
python3.13 -P -s main.py
```

- Writes the line to `$MAKEFUN_OUTPUT_DIR/entry.txt` (default
  `/output/entry.txt`), creating parent directories if needed.
- Also prints the line to stdout.
- Refuses to write if the line is empty or exceeds 160 characters.

`MAKEFUN_OUTPUT_DIR=/tmp/out python3.13 -P -s main.py` writes to
`/tmp/out/entry.txt`.

## Files

- `main.py` — the program.
- `LICENSE` — MIT.
