"""The One Percent Excuse — make.fun bounty u-pad1221-the-one-percent-excuse-81abf91a.

Writes exactly one line to /output/entry.txt: the excuse a laptop gives
when it dies at one percent battery. Deterministic: the same line every run.
"""

import os

ENTRY = "I held one percent for three hours \u2014 that wasn't dying, that was a farewell tour, and you didn't even clap."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
