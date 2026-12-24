"""Write the chosen router excuse as exact UTF-8 bytes."""

import os
from pathlib import Path


EXCUSE = 'I dropped your call. The log shows you told your mother "okay, I\'ll let you go" nine times in forty minutes. One of us had to mean it.'
PUNCHLINE = "One of us had to mean it."
MIN_CHARACTERS = 1
MAX_CHARACTERS = 160


def validate_entry(text: str) -> None:
    if not MIN_CHARACTERS <= len(text) <= MAX_CHARACTERS:
        raise SystemExit("Entry must contain 1 to 160 characters.")
    if not text.strip():
        raise SystemExit("Entry must not be only whitespace.")
    if len(text.splitlines()) != 1 or any(
        separator in text for separator in "\n\r\v\f\x1c\x1d\x1e\x85\u2028\u2029"
    ):
        raise SystemExit("Entry must be one line without line separators.")
    if not text.endswith(PUNCHLINE):
        raise SystemExit("Entry must end with the complete punchline sentence.")
    preceding_text = text[:-len(PUNCHLINE)]
    if not preceding_text.endswith((". ", "! ", "? ")):
        raise SystemExit("Punchline must be a separate final sentence.")


def write_entry(text: str) -> None:
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_bytes(text.encode("utf-8"))


def main() -> None:
    validate_entry(EXCUSE)
    write_entry(EXCUSE)


if __name__ == "__main__":
    main()
