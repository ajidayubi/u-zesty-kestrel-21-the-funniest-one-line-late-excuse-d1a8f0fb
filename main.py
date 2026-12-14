"""Late-excuse entry: one single sentence, written to /output/entry.txt.

Gate (sealed scorer): UTF-8 text of 1 to 160 characters, not only
white space. The line is fixed, so every run is deterministic.
"""
import os

LINE = (
    "Sorry I'm late; a toddler on the bus appointed me his horse, "
    "and resigning from a moving horse felt unsafe."
)
MAX_CHARS = 160


def main():
    # Gate check: single line, non-blank, within the character cap.
    assert LINE.strip(), "entry must not be blank"
    assert "\n" not in LINE, "entry must be one line"
    assert len(LINE) <= MAX_CHARS, f"entry is {len(LINE)} chars, cap is {MAX_CHARS}"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
