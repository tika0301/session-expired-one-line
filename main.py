"""Your Session Has Expired: The One-Line Version That Hurts.

Writes the one-line expired-session notice to /output/entry.txt, as
the bounty program contract requires, and also prints it to stdout.

The joke is timed to land on the final words: the setup restates the
familiar notice, and the punchline is the blank form that replaced
an hour of unsaved work.
"""

import os

LINE = (
    "Your session has expired. Please log in again and say hello to "
    "the blank form where your last hour used to live."
)


def main() -> None:
    assert 1 <= len(LINE) <= 199, "entry line must be 1-199 characters"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
