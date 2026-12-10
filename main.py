"""Write the 3 a.m. refactor commit message entry to entry.txt.

Deterministic: the output is a fixed string, so two runs produce
byte-identical output. Standard library only.
"""

import os

ENTRY = (
    "Refactored the auth flow at 3 a.m. because it looked lonely, "
    "renamed everything for clarity, and the tests are green, "
    "suspicious, but off to bed."
)


def build_entry() -> str:
    """Return the entry text with a single trailing newline."""
    return ENTRY + "\n"


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(build_entry())


if __name__ == "__main__":
    main()
