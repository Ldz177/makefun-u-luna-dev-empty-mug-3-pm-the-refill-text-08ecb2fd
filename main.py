"""Empty Mug, 3 PM: The Refill Text — writes the one text to /output/entry.txt."""

import os

TEXT = (
    "3:07. Empty since your 2:15 meeting; the spoon just filed for custody. "
    "Please refill me before I text the kettle directly."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
