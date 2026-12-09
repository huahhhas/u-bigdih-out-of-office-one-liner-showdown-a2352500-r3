"""Out-of-office one-liner entry.

Writes a single funny out-of-office line to /output/entry.txt.
Stdlib only, deterministic, no network.
"""

import os

LINE = "Out of office — my autoresponder has unionised and is now rejecting your email on my behalf."

OUTPUT_PATH = os.environ.get("OUTPUT_PATH", "/output/entry.txt")


def validate_line(line: str) -> None:
    # Gate: the entry must be exactly one non-empty line of at most
    # 120 characters. Fail loudly here instead of shipping a
    # malformed entry that the judge would reject.
    if not line:
        raise ValueError("entry line must not be empty")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if len(line) > 120:
        raise ValueError(f"entry line is {len(line)} chars, over the 120-char gate")


def main() -> None:
    validate_line(LINE)
    output_dir = os.path.dirname(OUTPUT_PATH)
    if output_dir:
        os.makedirs(output_dir, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
