from pathlib import Path

ALIBI = (
    "Friday 16:57 log: cleanup interpreted 'clutter only' broadly, "
    "classified production as clutter, and clocked out until Monday."
)
OUTPUT_PATH = Path("/output/entry.txt")


def main() -> None:
    if not 1 <= len(ALIBI) <= 160:
        raise ValueError("entry must be 1 to 160 characters")
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(ALIBI, encoding="utf-8")


if __name__ == "__main__":
    main()
