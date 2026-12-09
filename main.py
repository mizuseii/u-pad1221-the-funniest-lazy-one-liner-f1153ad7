"""make.fun bounty entry: "The Funniest Lazy One-Liner".

Writes a single original lazy one-liner to /output/entry.txt.

Deterministic: no network, no randomness, no environment input beyond the
output directory. The line is 63 characters, one line, no trailing newline.
The read-back gate checks byte identity, exact byte length, and that the
file does not end with a newline.
"""

import os

ENTRY = "I set an alarm to remind myself to take a nap, then snoozed it."


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")

    # Gate: 1-200 characters, not only whitespace, single line, no newline.
    assert 1 <= len(ENTRY) <= 200, "entry must be 1-200 characters"
    assert ENTRY.strip(), "entry must not be only whitespace"
    assert "\n" not in ENTRY and "\r" not in ENTRY, "entry must be one line"

    # Explicit UTF-8 write, no trailing newline.
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)

    # Read-back verification: raw bytes byte-identical to the entry, with
    # no trailing newline and an exact byte length match.
    with open(path, "rb") as f:
        raw = f.read()
    assert raw == ENTRY.encode("utf-8"), "read-back mismatch"
    assert len(raw) == len(ENTRY.encode("utf-8")), "read-back length mismatch"
    assert not raw.endswith(b"\n") and not raw.endswith(b"\r"), (
        "entry must not end with a newline"
    )
    assert raw.decode("utf-8") == ENTRY, "read-back decode mismatch"


if __name__ == "__main__":
    main()
