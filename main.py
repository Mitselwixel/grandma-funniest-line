"""Write Grandma's funniest one-line text to /output/entry.txt."""

import os

LINE = (
    "I hid your birthday money in a book because you'd never open one, "
    "sweetheart. Chapter twelve."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
