"""I Believed in You.

Draft pass against the judge brief (funny, original, instantly
clear; gate 1-140 chars): 'tell my charger I loved her' and
browser-history variants are recycled. The kept line blames the owner
with a specific, visual cause - the charger left in the bag that was
'too heavy to bring' - then twists to mock-heartbreak with 'I believed
in you.' 100 characters, one breath, lands on first read.
"""

import os

ENTRY = 'At 3%, my final words: the charger is in the bag you said was too heavy to bring. I believed in you.'


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
