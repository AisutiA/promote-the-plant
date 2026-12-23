"""Promote the Plant: the houseplant files its performance review."""

import os

ENTRY_TEXT = (
    "Review: waters me out of guilt, vents to me at midnight. "
    "Promote the plant, not the human."
)


def save_review() -> str:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ENTRY_TEXT)
    return ENTRY_TEXT


if __name__ == "__main__":
    review = save_review()
    print(review)
