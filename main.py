"""Write one sick-day excuse line to the output directory.

The whole entry is a single sentence. I kept it deadpan and specific:
an immune system that organized itself overnight is funnier to me than
another vague stomach bug, and it still reads instantly as "sick".
"""

import os

LINE = (
    "I can't come in — my immune system unionized at 3 a.m., "
    "voted to strike, and left my fever in charge of negotiations."
)


def validate(line: str) -> str:
    """Return the line unchanged, or raise if it breaks the gate rules."""
    if not line or not line.strip():
        raise ValueError("entry line must not be empty")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be exactly one line")
    if not 1 <= len(line) <= 160:
        raise ValueError(f"entry must be 1-160 characters, got {len(line)}")
    # Round-trip through UTF-8 so a stray surrogate can never reach disk.
    line.encode("utf-8").decode("utf-8")
    return line


def main() -> None:
    line = validate(LINE)
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(line + "\n")


if __name__ == "__main__":
    main()
