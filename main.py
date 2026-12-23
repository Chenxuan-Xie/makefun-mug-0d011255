#!/usr/bin/env python3
"""Refill the Loyal One.

3 PM. The desk mug has been empty since 11, ring and all, while
the plant got watered, Greg's ego got fed, and forty emails got
answered. So the mug sends one text. This program delivers it.
"""

import pathlib

# The text message, exactly as the mug typed it (lowercase, hurt).
mug_text = (
    "hey, it's me — your mug, empty since 11, ring and all. "
    "you watered the plant, fed Greg's ego, answered 40 emails. "
    "3pm. refill the loyal one."
)

LIMIT = 160
DESTINATIONS = (pathlib.Path("/output/entry.txt"), pathlib.Path("output/entry.txt"))


def vet(message):
    """Return a list of reasons the text cannot be sent, if any."""
    reasons = []
    if message.strip() == "":
        reasons.append("a blank text says nothing, even for a mug")
    if any(ch in message for ch in "\n\r\t"):
        reasons.append("one text, one line, no stray whitespace tricks")
    if message != message.strip():
        reasons.append("trim the edges; the mug is not sloppy")
    over = len(message) - LIMIT
    if over > 0:
        reasons.append("over the %d-character limit by %d" % (LIMIT, over))
    return reasons


def post(message):
    """Leave the text where the judge picks it up, else locally."""
    last_error = None
    for spot in DESTINATIONS:
        try:
            spot.parent.mkdir(parents=True, exist_ok=True)
            spot.write_text(message, encoding="utf-8")
            spot.chmod(0o644)
            return spot
        except OSError as err:  # judge folder absent on a dev machine
            last_error = err
    raise SystemExit("could not deliver the mug's text: %s" % last_error)


def headroom(message):
    """Characters the mug chose not to spend on more complaints."""
    return LIMIT - len(message)


def main():
    trouble = vet(mug_text)
    if trouble:
        for reason in trouble:
            print("not sending:", reason)
        raise SystemExit(1)
    spot = post(mug_text)
    print(mug_text)
    print(
        "sent: %d/%d characters (%d spare) to %s"
        % (len(mug_text), LIMIT, headroom(mug_text), spot)
    )


if __name__ == "__main__":
    main()
