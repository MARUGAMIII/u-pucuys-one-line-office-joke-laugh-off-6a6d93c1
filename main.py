"""One-Line Office Joke Laugh-Off entry.

Writes a single original one-line joke about office life to
/output/entry.txt, exactly as the competition contract requires:
one line, 1-200 characters, plain ASCII, no trailing newline.
Standard library only; no input, no network.

The joke is validated against the contract before it is written,
so a bad joke fails loudly here instead of silently failing the
sealed gate on the server.
"""

import os
import sys

JOKE = "I asked for a raise and my boss gave me a standing desk, so now I earn the same money but taller."

OUTPUT_PATH = "/output/entry.txt"

# Contract limits from the competition gate: 1-200 characters, UTF-8,
# not only white space, and a single line (no newline inside).
MIN_LENGTH = 1
MAX_LENGTH = 200


def validate_joke(joke: str) -> None:
    """Check the joke against the competition gate; exit with a clear
    error message instead of writing an entry the gate would reject."""
    if not (MIN_LENGTH <= len(joke) <= MAX_LENGTH):
        print(
            f"error: joke is {len(joke)} characters, must be "
            f"{MIN_LENGTH}-{MAX_LENGTH}",
            file=sys.stderr,
        )
        sys.exit(1)
    if not joke.isascii():
        print("error: joke must be plain ASCII", file=sys.stderr)
        sys.exit(1)
    if "\n" in joke or "\r" in joke:
        print("error: joke must be a single line", file=sys.stderr)
        sys.exit(1)
    if not joke.strip():
        print("error: joke must not be only white space", file=sys.stderr)
        sys.exit(1)


def main() -> None:
    validate_joke(JOKE)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(JOKE)


if __name__ == "__main__":
    main()
