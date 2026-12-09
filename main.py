"""Out-of-office one-liner entry.

Writes a single funny out-of-office line to /output/entry.txt.
Stdlib only, deterministic, no network.
"""

import os

LINE = "Out of office — my autoresponder has unionised and is now rejecting your email on my behalf."

OUTPUT_PATH = os.environ.get("OUTPUT_PATH", "/output/entry.txt")


def main() -> None:
    output_dir = os.path.dirname(OUTPUT_PATH)
    if output_dir:
        os.makedirs(output_dir, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
