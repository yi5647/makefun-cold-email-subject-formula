"""The Cold-Email Subject Line Formula — make.fun entry.

Writes the one-line formula to /output/entry.txt.
"""
import os

ENTRY = (
    "Formula: [specific win] for [their team], minus [hated task]? "
    "Example: Churn cut 18% for support teams, minus the spreadsheets "
    "— open to it, Maya?"
)


def main() -> None:
    if not 1 <= len(ENTRY) <= 180:
        raise ValueError("entry must be 1-180 characters")
    if len(ENTRY.split()) > 25:
        raise ValueError("entry must be at most 25 words")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    print(f"wrote /output/entry.txt ({len(ENTRY)} characters, {len(ENTRY.split())} words)")


if __name__ == "__main__":
    main()
