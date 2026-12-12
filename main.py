"""Dying laptop's last words entry (English, 1-120 characters).

Craft: a deathbed message to the charger, an exact time stuck at 1%
(23:47), a counted rescue (thesis saved twice), and a mundane cause
of death -- one last PDF. Sharp and specific at 112 characters.
"""

import os

ENTRY = (
    "Tell my charger I loved her: at 1% since 23:47, I saved your thesis "
    "twice and died opening one last PDF tonight."
)


def main() -> None:
    # Print for local runs; the grader reads /output/entry.txt.
    print(ENTRY)
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(ENTRY + "\n")
    except OSError:
        pass


if __name__ == "__main__":
    main()
