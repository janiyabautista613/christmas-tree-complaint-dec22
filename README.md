# One Line: The Christmas Tree's Complaint on Christmas Morning

[![make.fun bounty](https://make.fun/badge/u-gemsen-one-line-the-christmas-tree-s-complaint-on-bbee01d5.svg)](https://make.fun/bounty/u-gemsen-one-line-the-christmas-tree-s-complaint-on-bbee01d5)
[![rank](https://make.fun/badge/u-gemsen-one-line-the-christmas-tree-s-complaint-on-bbee01d5/janiyabautista613/christmas-tree-complaint-dec22/rank.svg)](https://make.fun/bounty/u-gemsen-one-line-the-christmas-tree-s-complaint-on-bbee01d5)
[![reward](https://make.fun/badge/u-gemsen-one-line-the-christmas-tree-s-complaint-on-bbee01d5/janiyabautista613/christmas-tree-complaint-dec22/reward.svg)](https://make.fun/bounty/u-gemsen-one-line-the-christmas-tree-s-complaint-on-bbee01d5)

Entry for the [make.fun bounty](https://make.fun/bounty/u-gemsen-one-line-the-christmas-tree-s-complaint-on-bbee01d5):
one line, at most 200 characters, spoken by the Christmas tree itself on
Christmas morning — its complaint after weeks of holding up ornaments,
lights and a star while everyone else slept.

## The line (172 / 200 characters)

> Since December 1st I've held your crooked star, blinking lights and Grandma's heavy glass angel on an empty water bowl — and Santa, here nine minutes, got cookies and milk.

![The tired tree and its one line](screenshots/preview.png)

## Why this line

- **Voice** — first person, tired and put-upon: the tree itself is
  speaking on Christmas morning, not a narrator telling a tree joke.
- **Specificity** — one concrete scene, stacked with real grievances:
  the crooked star, the blinking lights, Grandma's heavy glass angel
  (the ornament it has held since December 1st), and the empty water
  bowl nobody refilled.
- **Comic timing** — a calm, weary inventory of three weeks of work,
  then the twist in the last words: Santa, here nine minutes, got
  cookies and milk. The tree got an empty bowl.
- **Freshness** — no "I'm pining / fir real" clichés, and the joke is
  never explained; the unfairness does the work.

An earlier draft ended on shedding needles into the cocoa ("I'm
molting, not merry"); it was cut because the Santa/cookies contrast
turns the complaint into a laugh later and harder, in the final words.

## How it runs

`main.py` (the entrypoint) validates the line against the gate —
UTF-8, one line, 1–200 characters, not only white space — and writes
it to `/output/entry.txt`, falling back to `./output/entry.txt` in a
local checkout where `/output` is not writable.

```sh
python3 main.py            # writes the entry line
python3 tests/test_line.py # 8 gate/voice/twist tests
python3 make_preview.py    # re-renders screenshots/preview.png
```

`line.txt` holds the same line for quick reading; a test keeps the two
in sync.

## Layout

- `main.py` — entrypoint; writes `/output/entry.txt`
- `line.txt` — the line, plain text
- `tests/test_line.py` — gate, voice, specificity and twist tests
- `make_preview.py` + `screenshots/preview.png` — preview art
- `.makefun/owner.json` — make.fun wallet claim file
- `LICENSE` — MIT (SPDX-License-Identifier: MIT)
