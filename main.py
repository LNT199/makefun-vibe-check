"""One-line vibe check entry for the make.fun Vibe Check bounty.

The entry is assembled from two named parts: a setup describing the
throwaway sales code, and a punchline where a legal team binds the
two-minute hack to a four-million-dollar SLA.
"""

import os

SETUP = (
    "Throwaway sales code ships in minute-stamped files"
    "\u2014demo_1358.py went live for a 2 p.m. call\u2014"
)

PUNCHLINE = (
    "and a Fortune 500 legal team just bound that two-minute hack "
    "to a $4M, 99.99% SLA."
)

ENTRY = SETUP + PUNCHLINE

# The entry is a single line: 174 characters, no trailing newline.
EXPECTED_LENGTH = 174


def main():
    assert len(ENTRY) == EXPECTED_LENGTH, f"entry is {len(ENTRY)} chars"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
