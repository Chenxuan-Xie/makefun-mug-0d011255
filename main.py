"""An empty desk mug texts at 3 PM: one text, max 160 chars."""
from pathlib import Path

ENTRY = "hey, it's me — your mug, empty since 11, ring and all. you watered the plant, fed Greg's ego, answered 40 emails. 3pm. refill the loyal one."
MAX_CHARS = 160


def main() -> None:
    line = ENTRY.strip()
    assert line and "\n" not in line, "entry must be a single non-empty line"
    assert len(line) <= MAX_CHARS, f"entry is {len(line)} chars, cap is {MAX_CHARS}"
    try:
        out = Path("/output/entry.txt")
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(line, encoding="utf-8")
    except OSError:
        out = Path("output/entry.txt")
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(line, encoding="utf-8")
    print(line)
    print(f"{len(line)} characters (cap {MAX_CHARS}) -> {out}")


if __name__ == "__main__":
    main()
