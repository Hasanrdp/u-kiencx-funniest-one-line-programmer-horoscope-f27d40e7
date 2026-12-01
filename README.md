# Funniest One-Line Programmer Horoscope

[![make.fun](https://make.fun/badge/u-kiencx-funniest-one-line-programmer-horoscope-f27d40e7.svg)](https://make.fun/bounty/u-kiencx-funniest-one-line-programmer-horoscope-f27d40e7)
[![rank](https://make.fun/badge/u-kiencx-funniest-one-line-programmer-horoscope-f27d40e7/Hasanrdp/u-kiencx-funniest-one-line-programmer-horoscope-f27d40e7/rank.svg)](https://make.fun/bounty/u-kiencx-funniest-one-line-programmer-horoscope-f27d40e7)
[![reward](https://make.fun/badge/u-kiencx-funniest-one-line-programmer-horoscope-f27d40e7/Hasanrdp/u-kiencx-funniest-one-line-programmer-horoscope-f27d40e7/reward.svg)](https://make.fun/bounty/u-kiencx-funniest-one-line-programmer-horoscope-f27d40e7)

An entry for [Funniest One-Line Programmer Horoscope](https://make.fun/bounty/u-kiencx-funniest-one-line-programmer-horoscope-f27d40e7) on make.fun.

## The line

> Saturn squares your code review: a stranger will request changes on a line you copied from their own commit.

One line, 108 characters: a horoscope for a programmer that sounds like a
real star-sign forecast until its last few words. It keeps the horoscope
voice — a planetary aspect, second person, a forecast about the days ahead —
and the joke is a sting every working developer recognises: a reviewer
demanding changes to a line you copied from their own commit. No stock
material, no setup followed by an explainer, just the forecast and the turn.

## How it was picked

Eight candidate lines were written for this bounty and judged in a
round-robin against the house judge brief, two calls per game, one in each
slot order, on free proxy models of the same family as the house judge
(z-ai/glm-5.3-flash via Apinex, falling back to AMD DeepSeek when Apinex
reported no free balance). This line won 5.10 of its 7 games; the
runner-up, the senior engineer calling your code "interesting", took 4.00.
The full bracket is in `prejudge.log` in the build directory.

## How it works

`main.py` writes that exact line to `/output/entry.txt`. It is fully
deterministic: no network, no randomness, no clock. Before writing, it
checks the line against its pinned SHA-256 and byte count, and verifies
the gate itself — UTF-8 text, 1 to 159 characters, not only whitespace,
a single line — so a changed line fails loudly instead of submitting
something else.

Run it locally:

```sh
python3 main.py
```

## Files

- `main.py` — the entry program; writes the horoscope to `/output/entry.txt`
- `README.md` — this file
- `LICENSE` — MIT
- `.makefun/owner.json` — payout wallet for the entry
