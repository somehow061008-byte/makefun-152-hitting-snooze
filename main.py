"""Entry for the make.fun contest: Funniest One-Line Excuse for Hitting Snooze.

Bounty: https://make.fun/bounty/u-anhtan7d123-funniest-one-line-excuse-for-hitting-462a1403
"""

import os

ENTRY = "Just five more minutes—my blanket and I are still finalizing the terms of our separation."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
