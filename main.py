"""Entry point for the 'Name the Final Boss' submission.

Writes the chosen boss name to /output/entry.txt.

Deterministic, Python standard library only, no network access
and no wall-clock use.
"""

import os

NAME = "The Last Silence"
DESTINATION = "/output/entry.txt"


def write_name(path: str, name: str) -> None:
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(name)


def main() -> None:
    write_name(DESTINATION, NAME)


if __name__ == "__main__":
    main()
