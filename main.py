"""Entry: a reusable cold-email subject-line formula plus one example."""

import os

ENTRY = (
    "Formula: Saw [specific signal] at [company] — want [result] "
    "without [pain]? Example: Saw checkout abandonment spike, Maya "
    "— want it fixed without touching your payment stack?"
)


def validate(text: str) -> str:
    """Enforce the brief: formula and example together under 40 words."""
    if "\n" in text.strip():
        raise ValueError("formula entry must be a single line")
    if len(text.split()) >= 40:
        raise ValueError("formula plus example must stay under 40 words")
    if "Formula:" not in text or "Example:" not in text:
        raise ValueError("entry needs both a formula and a filled example")
    if "[" not in text or "]" not in text:
        raise ValueError("formula needs fill-in slots")
    return text


def main() -> None:
    text = validate(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(text + "\n")


if __name__ == "__main__":
    main()
