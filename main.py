"""The alarm clock's own excuse for not waking you, in its voice."""

import os

EXCUSE = (
    "I rang at 7:00 sharp; you snoozed me nine times and threw me at the "
    "wall. At some point a clock keeps its dignity and lets you be late."
)


def main() -> None:
    directory = os.environ.get("ENTRY_OUTPUT_DIR", "/output")
    os.makedirs(directory, exist_ok=True)
    with open(os.path.join(directory, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(EXCUSE + "\n")


if __name__ == "__main__":
    main()
