"""Smoke Detector Restaurant Review: one line, max 180 characters."""

import os
import re

ENTRY = (
    "1 star ★☆☆☆☆: smoke detector called my burnt chicken 'boldly cremated,' "
    "screamed through dinner, and rated the chef waving a towel as "
    "'aggressive seasoning.'"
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
    assert re.search(r"\b[1-5]\s*stars?\b", lowered), "missing explicit star rating"
    assert entry.count("★") + entry.count("☆") == 5, "star row must total five glyphs"
    # The reviewer and the crime scene must both be named, not either or.
    assert "smoke detector" in lowered or "smoke alarm" in lowered, (
        "entry must name the smoke detector or smoke alarm"
    )
    assert "burnt" in lowered, "entry must name the burnt food"
    assert any(food in lowered for food in ("chicken", "toast", "dinner", "lasagna")), (
        "entry must name a recognisable dinner"
    )
    # Punchline machinery: a quoted critic verdict plus a relatable kitchen
    # panic detail, so the laugh lands instead of trailing off.
    assert entry.count("'") >= 2, "entry needs a quoted critic verdict"
    assert any(
        beat in lowered
        for beat in ("towel", "seasoning", "cremated", "screamed", "extinguisher")
    ), "entry needs a vivid punchline beat"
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
