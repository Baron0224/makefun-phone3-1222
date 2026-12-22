"""I Believed in You - a phone spends its last 3% on blame.

Revision pass after drafting: the line is unchanged (100 of 140
characters), but the program now states its own gate check before
writing, so a future edit that breaks the length limit fails
loudly instead of scoring zero in silence.
The mechanism is specific-cause blame plus mock-heartbreak:
the charger existed, the bag existed, only the will was missing.
"""

import os

OPENING = "At 3%, my final words:"
CAUSE = "the charger is in the bag you said was too heavy to bring."
SIGNOFF = "I believed in you."
ENTRY = " ".join([OPENING, CAUSE, SIGNOFF])
LIMIT = 140  # sealed gate: 1 to 140 characters, UTF-8


def main():
    assert 1 <= len(ENTRY) <= LIMIT, len(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
