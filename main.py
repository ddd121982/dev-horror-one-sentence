"""The One-Sentence Dev Horror Story.

One sentence, 200 characters or fewer: a Friday deploy, a database with
no backup, and a rollback password that just leaked — then silence, while
the status page insists everything is fine.
"""

import os

STORY = (
    "Friday, 6pm, the deploy went out, the database had no backup, and "
    "the only one with the rollback password had just leaked it — then "
    "production went quiet, and the status page said all green."
)


def build_story() -> str:
    """Return the story, checking it fits the gate (1-200 chars)."""
    text = STORY.strip()
    if not 1 <= len(text) <= 200:
        raise ValueError(f"story must be 1-200 chars, got {len(text)}")
    return text


def main() -> None:
    text = build_story()
    target = "/output/entry.txt"
    try:
        os.makedirs(os.path.dirname(target), exist_ok=True)
        with open(target, "w", encoding="utf-8") as handle:
            handle.write(text)
    except OSError:
        # Local runs may not be able to write /output; use ./output instead.
        os.makedirs("output", exist_ok=True)
        with open(os.path.join("output", "entry.txt"), "w", encoding="utf-8") as handle:
            handle.write(text)


if __name__ == "__main__":
    main()
