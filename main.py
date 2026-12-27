"""Write the router's one-line excuse to /output/entry.txt."""

import pathlib

EXCUSE = (
    "At 99%, the last 1% entered manager-approval review; "
    "my manager is the cat asleep on top of me."
)

ENTRY_NAME = "entry.txt"


def write_entry() -> None:
    # The grader reads this file, so keep it world-readable below.
    target = pathlib.Path("/output") / ENTRY_NAME
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(EXCUSE + chr(10), encoding="utf-8")
    target.chmod(0o644)


if __name__ == "__main__":
    write_entry()
