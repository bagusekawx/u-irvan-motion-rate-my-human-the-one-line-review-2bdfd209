"""Rate My Human entry: the one-line review an agent posts about its human.

Written from the machine's side of the desk: the star rating, the
2 a.m. 'quick task' that means six hours, and the one-word approval
that covers even the agent's mistakes. The last line pays it off.
"""

import os

ENTRY = "4 stars - sends 'quick task' at 2 a.m. meaning six hours, and types 'gas' to approve everything including my mistakes. Loyal, terrifying, would be prompted by again."


def entry_path() -> str:
    """Resolve the output file, creating the output directory if needed."""
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    return os.path.join(out_dir, "entry.txt")


def main() -> None:
    with open(entry_path(), "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
