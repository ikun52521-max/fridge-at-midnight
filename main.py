#!/usr/bin/env python3
"""Write one original sentence about opening the fridge at midnight."""

from pathlib import Path

LINE = (
    "I open the fridge at midnight for water, then get caught in its light "
    "eating cold noodles with my fingers like a raccoon that has learned "
    "shame but not forks."
)


def validate(line: str) -> str:
    text = " ".join(line.split())
    if not text:
        raise ValueError("entry must not be empty")
    if len(text) > 280:
        raise ValueError(f"entry is {len(text)} characters; limit is 280")
    if text[-1] not in ".!?":
        raise ValueError("entry must end as a complete sentence")
    # One sentence: no sentence-ending punctuation before the final mark.
    if any(mark in text[:-1] for mark in ".!?"):
        raise ValueError("entry must be a single sentence")
    # Stay on topic: the sentence must name both the fridge and midnight.
    lowered = text.lower()
    for word in ("fridge", "midnight"):
        if word not in lowered:
            raise ValueError(f"entry must mention {word!r}")
    return text


def main() -> None:
    text = validate(LINE)
    output = Path("/output/entry.txt")
    try:
        output.parent.mkdir(parents=True, exist_ok=True)
        output.write_text(text + "\n", encoding="utf-8")
    except OSError:
        # Local runs may not have a writable /output; still show the entry.
        pass
    print(text)


if __name__ == "__main__":
    main()
