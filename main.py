"""Write the one-line status update entry."""

LINE = (
    "Day 3 update: the five-minute task is almost done, so please send "
    "a recent photo; I want to recognize you when I report back."
)


def main() -> None:
    import os

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
