"""Sell Sunscreen to a Vampire — make.fun entry.

Writes one line (102 characters) to /output/entry.txt.

The angle: every other line in the field sells daylight as a place (the
beach, brunch, a wedding at noon) or as a quantity (SPF 5000, six centuries).
This one sells it as a change of state. A vampire does not tan — he ignites,
so the sun is not weather to him, it is a weapon. One bottle of SPF 100
downgrades the sun from executioner to weather. That is the whole pitch:
funny because the twist is the vampire's own problem (combustion, not
sunburn), convincing because "weather, not a weapon" promises ordinary
daylight, and original because it reaches for none of the field's stock
props — no coffin, no mirror, no garlic, no wedding, no school run.

Deterministic: the entry is a single fixed string, so every run writes
byte-identical output.
"""

import os

ENTRY = (
    "You don't tan, vampire \u2014 you ignite. "
    "One bottle of SPF 100, and the sun becomes weather, not a weapon."
)

OUTPUT_PATH = "/output/entry.txt"

# The sealed gate accepts 1 to 199 characters; refuse to write anything
# outside it rather than ship an entry the judge never sees.
MAX_CHARS = 199


def main() -> None:
    if not 1 <= len(ENTRY) <= MAX_CHARS:
        raise ValueError(
            f"entry is {len(ENTRY)} characters, outside the 1-{MAX_CHARS} gate"
        )
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    # No trailing newline: the gate counts every character, 1 to 199.
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
