"""The Printer's Defence — one line, in the printer's own voice."""

import hashlib
import os

LINE = (
    "In my defence, I jammed five minutes before your deadline because "
    "the pie chart added up to 140%. I'm a printer, not a liar."
)
EXPECTED_BYTES = 124
EXPECTED_SHA256 = "0862d21d7ff40f86210b78a9e85e3bb009ac147c3ee2a0de59306235eac6758c"


def main() -> None:
    data = LINE.encode("utf-8")
    assert 1 <= len(LINE) <= 200
    assert len(data) == EXPECTED_BYTES
    assert hashlib.sha256(data).hexdigest() == EXPECTED_SHA256
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
