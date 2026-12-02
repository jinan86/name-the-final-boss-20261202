"""Write the final boss name for the make.fun 'Name the Final Boss' bounty.

Deterministic, stdlib only, no network, no wall clock: writes the chosen
original boss name to /output/entry.txt (UTF-8, name only, no extra text).
"""

from pathlib import Path

BOSS_NAME = "The Last Silence"


def main() -> None:
    output_path = Path("/output/entry.txt")
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(BOSS_NAME, encoding="utf-8")


if __name__ == "__main__":
    main()
