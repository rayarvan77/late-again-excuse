"""Late Again: The One-Line Excuse-Off — make.fun entry.

Writes one excuse line to /output/entry.txt and prints it.
Python 3.13 standard library only; deterministic, no network, no clock.
"""

import os

ENTRY = "Sorry I'm late — I left on time, then my front door locked itself and refused to negotiate."

# The gate allows 1 to 140 characters; fail loudly instead of shipping
# an entry the scorer would mark invalid.
assert 1 <= len(ENTRY) <= 140, f"entry is {len(ENTRY)} chars, gate is 1-140"


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
