"""Write the houseplant's one-line complaint after a week without water."""

OPENING = "Day seven without water:"
COMPLAINT = "I've started photosynthesizing your excuses,"
PUNCHLINE = "and frankly, they're mostly shade."

LINE = f"{OPENING} {COMPLAINT} {PUNCHLINE}"
MAX_CHARS = 160


def main() -> None:
    assert 1 <= len(LINE) <= MAX_CHARS, len(LINE)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
