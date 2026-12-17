import os
import re
from pathlib import Path

ENTRY = "You walked past my bone-dry pot with an iced coffee, and I'm taking it personally."
URL_PATTERN = re.compile(r"https?://|www\.", re.IGNORECASE)


def validate_entry(text: str) -> str:
    """Ensure the entry is a single clean line within 1-160 chars without URLs."""
    if text != text.strip():
        raise ValueError("Entry must not have leading or trailing whitespace.")
    if "\n" in text or "\r" in text:
        raise ValueError("Entry must be a single line.")
    if not (1 <= len(text) <= 160):
        raise ValueError(f"Entry length must be 1-160 chars, got {len(text)}.")
    if URL_PATTERN.search(text):
        raise ValueError("Entry must not contain URLs.")
    return text


def main() -> None:
    entry = validate_entry(ENTRY)
    print(entry)

    output_dir_env = os.environ.get("MAKEFUN_OUTPUT_DIR")
    output_dir = Path(output_dir_env) if output_dir_env else Path("/output")

    if output_dir.is_dir():
        try:
            (output_dir / "entry.txt").write_text(entry + "\n", encoding="utf-8")
        except OSError:
            pass


if __name__ == "__main__":
    main()
