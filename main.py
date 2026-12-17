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


def main() -> None:
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(LINE + "\n")
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as f:
            f.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
