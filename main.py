#!/usr/bin/env python3
"""Reusable product-photo prompt formula plus one filled example.

The entry text is a fill-in template with every photographic decision
locked as a slot, followed by the same formula filled in for one small
product, kept under 120 words and inside the 780-character gate.
"""

import os
import sys

FORMULA = (
    "FORMULA: Studio e-commerce photo of [PRODUCT: material, colour, "
    "finish], centred on [BACKGROUND: seamless matte white/pastel], "
    "[ANGLE: straight-on / 45-degree three-quarter], [LENS: 85mm, f/8, "
    "full product in focus], [LIGHT: large softbox upper-left, white "
    "reflector right, soft shadow beneath], one [PROP: single lifestyle "
    "cue, blurred], [STYLE: minimal premium, true colour, crisp label], "
    "no text, no hands, no distortion, 4:5 crop."
)

EXAMPLE = (
    "EXAMPLE: Studio e-commerce photo of a matte sage ceramic mug, "
    "centred on seamless warm-white, 45-degree three-quarter, 85mm at "
    "f/8, softbox upper-left with soft shadow, one blurred linen napkin, "
    "minimal premium, true colour, crisp glaze, no text, no hands, 4:5."
)

MAX_CHARS = 780
MAX_WORDS = 120


def build_entry():
    """Join formula and example; assert the gate and word cap hold."""
    text = " ".join((FORMULA + " " + EXAMPLE).split())
    assert len(text) <= MAX_CHARS, len(text)
    assert len(text.split()) < MAX_WORDS, len(text.split())
    # Every photographic decision must stay locked as a named slot.
    for slot in ("[PRODUCT", "[BACKGROUND", "[ANGLE", "[LENS",
                 "[LIGHT", "[PROP", "[STYLE"):
        assert slot in FORMULA, slot
    return text


def save(text):
    """Persist the entry for the sealed scorer; failures only warn."""
    target = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    try:
        folder = os.path.dirname(target)
        if folder:
            os.makedirs(folder, exist_ok=True)
        with open(target, "w", encoding="utf-8") as fh:
            fh.write(text + "\n")
        try:
            os.chmod(target, 0o644)
        except OSError:
            pass
    except OSError as err:
        print(f"warning: cannot write {target}: {err}", file=sys.stderr)


def main():
    text = build_entry()
    save(text)
    print(text)
    return 0


if __name__ == "__main__":
    sys.exit(main())
