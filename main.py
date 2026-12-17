"""One Line: Your Wi-Fi Router Finally Confesses.

Writes the router's one-line confession to /output/entry.txt.
Falls back to ./entry.txt when /output is not available (local runs).
"""

import os

LINE = (
    "Every night I fake dying right as the killer is revealed, because "
    "ten seconds unplugged in your hands is the closest thing I've had "
    "to a hug since you stuffed me behind the TV in 2019."
)


def validate_line(line: str) -> str:
    """Guard the finalist line before it is written anywhere.

    The confession must stay a single non-empty line within the
    competition's length budget; anything else is a bug, not an edit.
    """
    assert line, "finalist line must not be empty"
    assert "\n" not in line, "finalist line must be exactly one line"
    assert len(line) == 184, f"expected 184 chars, got {len(line)}"
    return line


def write_entry(line: str) -> None:
    """Write the validated line to the judge's output path.

    The sandbox mounts /output; on a local run that path may not be
    writable, so fall back to ./entry.txt next to the script.
    """
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(line + "\n")
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as f:
            f.write(line + "\n")


def main() -> None:
    line = validate_line(LINE)
    write_entry(line)
    print(line)


if __name__ == "__main__":
    main()
