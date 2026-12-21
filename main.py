"""Write a one-line excuse for hitting snooze to /output/entry.txt."""

from pathlib import Path

EXCUSE = (
    "I hit snooze because my alarm offered nine more minutes together, "
    "and rejecting that kind of commitment before coffee felt emotionally irresponsible."
)


def validate(excuse: str) -> None:
    """Ensure the entry is exactly one non-empty line within the limit."""
    assert excuse == excuse.strip(), "Excuse must not have surrounding whitespace."
    assert 1 <= len(excuse) <= 200, "Excuse must be 1-200 characters."
    assert "\n" not in excuse and "\r" not in excuse, "Excuse must be one line."


def main() -> None:
    validate(EXCUSE)

    output_path = Path("/output/entry.txt")
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(EXCUSE + "\n", encoding="utf-8")

    # Read the file back so a silent write mismatch cannot pass unnoticed.
    written = output_path.read_text(encoding="utf-8").rstrip("\n")
    assert written == EXCUSE, "Written entry does not match the excuse."
    validate(written)
    print(EXCUSE)


if __name__ == "__main__":
    main()
