#!/usr/bin/env python3
"""One sentence that makes a stranger smile — make.fun entry.

Writes the entry line verbatim to /output/entry.txt, the path the grader
gates on (UTF-8 text, 1-280 characters, one sentence, no links, no wallet
addresses).

The line (revised — revision pass vs the judge criteria):
    At 7:40 you gave your umbrella to the old man at the bus stop, so I
    bought you coffee — the barista winked and said the next one's on
    the house.
Revision notes: direct "you" address makes the stranger reading it the
hero of a small kindness (criterion 1); exact time 7:40 + bus stop +
umbrella = one concrete scene, not a generic platitude (criterion 4);
the barista's wink and spoken offer end the sentence on an action, a
warm twist rather than a static conclusion; dropped the "a" before
"coffee" to tighten the rhythm and shave bytes for the size tie-break.
"""

from pathlib import Path

ENTRY = (
    "At 7:40 you gave your umbrella to the old man at the bus stop, "
    "so I bought you coffee \u2014 the barista winked and said the "
    "next one's on the house."
)

OUTPUT_PATH = Path("/output/entry.txt")


def main() -> None:
    text = ENTRY.strip()
    assert text, "entry must not be empty"
    assert 1 <= len(text) <= 280, f"entry is {len(text)} chars, must be 1-280"
    assert text.count(".") == 1 and text.endswith("."), (
        "entry must read as a single sentence"
    )
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(text, encoding="utf-8")
    print(f"wrote {len(text)} chars ({len(text.encode('utf-8'))} bytes) "
          f"to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
