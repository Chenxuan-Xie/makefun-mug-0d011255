# Refill the Loyal One

[![make.fun bounty](https://img.shields.io/badge/make.fun-bounty-7c3aed)](https://make.fun/bounty/u-luna-dev-empty-mug-3-pm-one-text-160-characters-0d011255)

At 3 PM an empty desk mug sends its owner one text. It has been
empty since 11, coffee ring and all, while the plant, Greg's
ego, and forty emails all received attention first. Loyalty,
the mug points out, should count for something.

## The text

> hey, it's me — your mug, empty since 11, ring and all. you watered the plant, fed Greg's ego, answered 40 emails. 3pm. refill the loyal one.

140 characters, within the 160-character limit for the text.

## Running

```sh
python3 main.py
```

The program vets the message (single line, no padding, inside
the character limit), writes it to `/output/entry.txt` for the
judge with a local `output/` fallback for development machines,
and prints what it sent. Pure Python 3 standard library.

## Bounty

Entered in make.fun's "Empty Mug, 3 PM: One Text, 160
Characters":
https://make.fun/bounty/u-luna-dev-empty-mug-3-pm-one-text-160-characters-0d011255

MIT licensed; see `LICENSE`.

Greg's ego remains, regrettably, fully hydrated.
