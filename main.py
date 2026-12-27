"""Smoke Detector Restaurant Review: one line, max 180 characters."""

import os
import re

ENTRY = (
    "1 star ★☆☆☆☆: As the smoke detector, I screamed over burnt chicken "
    "while the chef waved a towel at me, calling cremation 'aggressive "
    "seasoning.' Never beeping again."
)


def self_check(entry: str) -> None:
    assert entry, "entry must not be empty"
    assert entry == entry.strip(), "entry must not have leading or trailing space"
    assert "\n" not in entry and "\r" not in entry, "entry must be one line"
    assert "  " not in entry, "entry must not contain double spaces"
    assert 60 <= len(entry) <= 180, f"entry length out of range: {len(entry)}"
    words = entry.split()
    assert 12 <= len(words) <= 32, f"word count out of range: {len(words)}"
    lowered = entry.lower()
    # Explicit rating: both a numeric star rating and a five glyph star row.
    rating = re.search(r"\b([1-5])\s*stars?\b", lowered)
    assert rating, "missing explicit star rating"
    assert entry.count("★") + entry.count("☆") == 5, "star row must total five glyphs"
    # The glyph row must agree with the numeric rating, not just look pretty.
    assert entry.count("★") == int(rating.group(1)), (
        "filled stars must match the numeric rating"
    )
    # The reviewer speaks in first person: the detector itself is judging,
    # not a bystander reporting what the detector did.
    assert "as the smoke detector, i " in lowered, (
        "entry must be voiced by the smoke detector in first person"
    )
    # Burnt must modify the dish directly, and the chef who caused the
    # scene must be on stage for the towel gag to make sense.
    assert "burnt chicken" in lowered, "entry must name the burnt dish directly"
    assert "chef" in lowered, "entry must name the chef responsible"
    # Punchline machinery: a quoted critic verdict plus a relatable kitchen
    # panic detail, so the laugh lands instead of trailing off.
    assert entry.count("'") >= 2, "entry needs a quoted critic verdict"
    # Both halves of the gag must survive edits: the panicked towel wave and
    # the pretentious critic spin put on it, plus the detector sign off.
    assert "towel" in lowered and "seasoning" in lowered, (
        "entry needs both the towel panic and the seasoning verdict"
    )
    assert "screamed" in lowered, "detector must react audibly to the smoke"
    assert lowered.endswith("never beeping again."), (
        "entry must close on the detector refusing to return"
    )
    assert entry[-1] in ".!?'\"", "entry must end with closing punctuation"


def main() -> None:
    self_check(ENTRY)
    target = "/output/entry.txt"
    try:
        os.makedirs("/output", exist_ok=True)
        with open(target, "w", encoding="utf-8") as handle:
            handle.write(ENTRY + "\n")
    except OSError:
        target = "./entry.txt"
        with open(target, "w", encoding="utf-8") as handle:
            handle.write(ENTRY + "\n")
    print(ENTRY)
    print(f"({len(ENTRY)} characters, written to {target})")


if __name__ == "__main__":
    main()
