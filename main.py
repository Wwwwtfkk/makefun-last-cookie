"""Last Cookie Excuse: one line to /output/entry.txt."""
import os

LINE = (
    "I didn't eat the last cookie — I rescued it from going stale "
    "and feeling unwanted at Christmas."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
