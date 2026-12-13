#!/usr/bin/env python3
"""Write one home recipe line: a dish and the trick that makes it home.

The trick is yesterday's rice fried in sambal until the grains crackle.
The coughing kitchen, and Mum insisting it is "not that spicy", are the
details anyone who grew up at that table would recognise as hers.
"""

from pathlib import Path

# The entry itself: one line, kept under the 200-character gate.
LINE = (
    "Mum's nasi goreng tastes like home because she fries yesterday's "
    "rice in sambal until the grains crackle, glisten, and make the "
    "kitchen cough \u2014 then calls it 'not that spicy.'"
)

# Preferred output location, with a local fallback for plain checkouts.
OUTPUT_DIRS = (Path("/output"), Path("./output"))


def validate_line(line: str) -> bytes:
    """Return the UTF-8 bytes to write, rejecting anything off-spec.

    The gate allows a single line of 1-200 characters, so check the
    length, forbid line breaks, and reject padding whitespace that
    would make the written line differ from the printed one.
    """
    if not 1 <= len(line) <= 200:
        raise ValueError(f"line is {len(line)} chars; gate allows 1-200")
    if "\n" in line or "\r" in line:
        raise ValueError("line must not contain a line break")
    if line != line.strip():
        raise ValueError("line must not start or end with whitespace")
    if not line.strip():
        raise ValueError("line must not be only whitespace")
    return (line + "\n").encode("utf-8")


def write_entry(payload: bytes) -> Path:
    """Write payload to entry.txt, trying each output directory in turn."""
    errors = []
    for directory in OUTPUT_DIRS:
        try:
            directory.mkdir(parents=True, exist_ok=True)
            target = directory / "entry.txt"
            target.write_bytes(payload)
            return target
        except OSError as exc:
            errors.append(f"{directory}: {exc}")
    raise OSError("could not write entry.txt (" + "; ".join(errors) + ")")


def main() -> None:
    """Validate the line, write it out, read it back, then print it."""
    payload = validate_line(LINE)
    target = write_entry(payload)
    # Read-back guards against a short or corrupted write passing silently.
    if target.read_bytes() != payload:
        raise RuntimeError(f"read-back from {target} does not match payload")
    print(LINE)


if __name__ == "__main__":
    main()
