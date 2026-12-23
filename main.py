"""Phone at 1%: The Funniest Excuse.

Writes one funny line in English (at most 140 characters) to
/output/entry.txt: the phone's own excuse for dying at 1% battery.
"""

import os

LINE = (
    "You spent 99% on 38 tabs, a flashlight, and a 4K video of soup. "
    "My last 1% is for the door: out."
)


def main() -> None:
    out_dir = os.environ.get("ENTRY_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(LINE + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
