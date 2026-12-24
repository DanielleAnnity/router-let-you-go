"""The router explains the dropped call.

Writes one line to /output/entry.txt; OUTPUT_DIR sends it somewhere else for a local run.
"""

import os
from pathlib import Path

GOODBYES = "nine times in forty minutes"
ALIBI = (
    'I dropped your call. The log shows you told your mother "okay, I\'ll let you go" '
    f"{GOODBYES}. One of us had to mean it."
)


def problems(line: str) -> list[str]:
    """The gate takes one line of 1 to 160 characters; the joke needs its last sentence last."""
    found = []
    if not 1 <= len(line) <= 160:
        found.append(f"{len(line)} characters, the gate takes 160")
    if len(line.splitlines()) != 1:
        found.append("more than one line")
    if not line.endswith("had to mean it."):
        found.append("the punchline is not at the end")
    return found


def main() -> None:
    if faults := problems(ALIBI):
        raise SystemExit("; ".join(faults))
    folder = Path(os.environ.get("OUTPUT_DIR", "/output"))
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "entry.txt").write_bytes(ALIBI.encode("utf-8"))


if __name__ == "__main__":
    main()
