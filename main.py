"""Write the one-line ramen recipe entry to entry.txt."""

import os
import sys
from pathlib import Path

ENTRY = "Simmer 3 cups water, kombu, 2 shiitake 10 min; whisk 1 tbsp miso tare, 1 tsp sesame oil; torch the tare till blistered; add the broth; boil fresh noodles 2 min; top with chashu, scallion, 7-min egg."

DEFAULT_OUTPUT_DIR = "/output"
OUTPUT_FILENAME = "entry.txt"
MIN_CHARS = 1
MAX_CHARS = 200


def validate_entry(entry):
    """Return an error message when entry violates make.fun gate rules."""
    if not MIN_CHARS <= len(entry) <= MAX_CHARS:
        return f"entry length must be between {MIN_CHARS} and {MAX_CHARS} characters"
    if not entry.strip():
        return "entry must not be blank"
    if "\n" in entry or "\r" in entry:
        return "entry must be a single line"
    return None


def output_path():
    """Resolve the output file from MAKEFUN_OUTPUT_DIR or the grader default."""
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", DEFAULT_OUTPUT_DIR))
    return out_dir / OUTPUT_FILENAME


def write_entry(path):
    """Create the output directory and write ENTRY as UTF-8 with one LF."""
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes((ENTRY + "\n").encode("utf-8"))


def main():
    """Validate the entry, write it, and report the resulting character count."""
    error = validate_entry(ENTRY)
    if error is not None:
        print(f"invalid entry: {error}", file=sys.stderr)
        return 1

    path = output_path()
    write_entry(path)
    print(f"wrote {path}: {len(ENTRY)} chars")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
