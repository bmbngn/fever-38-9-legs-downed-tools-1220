# SPDX-License-Identifier: MIT
"""One-line excuse for calling in sick.

This replaces an earlier symptom-inventory angle with a totally
different one: no diagnosis, no thermometer, no body part resigning.
Instead the excuse proves itself with three concrete brain-fog
mix-ups in escalating order -- keys refrigerated, milk pocketed, and
finally an attempt to unlock the front door with a yoghurt. The last
image is the punchline, so the line ends on its strongest beat.
"""

import os

ENTRY = (
    "Calling in sick: I put my keys in the fridge, my milk in my "
    "coat pocket, and just tried to unlock the front door with "
    "a yoghurt."
)

MAX_CHARS = 160

# Words from the retired angle must stay absent so the replacement is
# a genuinely different joke, not a rewording of the old one.
RETIRED_WORDS = ("fever", "thermometer", "immune", "voice", "legs")


def validate(text):
    """Check the sealed gate's rules before anything is written."""
    if not isinstance(text, str):
        raise TypeError("entry must be text")
    if not text.strip():
        raise ValueError("entry must not be only white space")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if len(text) > MAX_CHARS:
        raise ValueError(
            "entry is %d characters, limit is %d" % (len(text), MAX_CHARS)
        )
    lowered = text.lower()
    for word in RETIRED_WORDS:
        if word in lowered:
            raise ValueError("retired angle word present: %s" % word)
    if not text.startswith("Calling in sick:"):
        raise ValueError("entry must open as a sick-day excuse")
    return text


def entry_stats(text):
    """Small diagnostic used when checking the line by hand.

    Reports the character count against the gate limit and confirms
    the three mix-ups still appear in their escalating order, ending
    on the yoghurt at the front door. Reordering them would put a
    weaker image last, so the order is guarded explicitly here.
    """
    beats = ("keys in the fridge", "milk in my coat pocket", "a yoghurt")
    positions = [text.find(beat) for beat in beats]
    if any(position < 0 for position in positions):
        raise ValueError("one of the three mix-ups is missing")
    if positions != sorted(positions):
        raise ValueError("mix-ups must escalate in order")
    if not text.endswith("a yoghurt."):
        raise ValueError("line must end on the yoghurt punchline")
    return {"chars": len(text), "limit": MAX_CHARS, "headroom": MAX_CHARS - len(text)}


def main():
    text = validate(ENTRY)
    entry_stats(text)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(text)


if __name__ == "__main__":
    main()
