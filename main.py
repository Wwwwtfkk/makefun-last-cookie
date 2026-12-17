"""Last Cookie Excuse entry: writes one excuse line."""
from pathlib import Path

LINE = (
    "I didn't eat the last cookie — I rescued it from going stale "
    "and feeling unwanted at Christmas."
)


def main() -> None:
    out = Path("/output")
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
    print(LINE)
    return 0


if __name__ == "__main__":
    main()
