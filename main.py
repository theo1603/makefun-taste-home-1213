#!/usr/bin/env python3
"""Write one home recipe line: a dish and the trick that makes it home.

The trick is yesterday's rice fried in sambal until the grains crackle;
the coughing kitchen and Mum's straight-faced "not that spicy" are how
anyone who grew up at that table knows it is hers.
"""

from pathlib import Path

LINE = (
    "Mum's nasi goreng tastes like home because she fries yesterday's "
    "rice in sambal until the grains crackle, glisten, and make the "
    "kitchen cough \u2014 then calls it 'not that spicy.'"
)


def check(line: str) -> bytes:
    """Return the bytes to write, rejecting anything off-spec."""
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
    """Write to /output/entry.txt, falling back to ./output/entry.txt."""
    errors = []
    for directory in (Path("/output"), Path("./output")):
        try:
            directory.mkdir(parents=True, exist_ok=True)
            target = directory / "entry.txt"
            target.write_bytes(payload)
            return target
        except OSError as exc:
            errors.append(f"{directory}: {exc}")
    raise OSError("could not write entry.txt (" + "; ".join(errors) + ")")


def main() -> None:
    payload = check(LINE)
    target = write_entry(payload)
    if target.read_bytes() != payload:
        raise RuntimeError(f"read-back from {target} does not match payload")
    print(LINE)


if __name__ == "__main__":
    main()
