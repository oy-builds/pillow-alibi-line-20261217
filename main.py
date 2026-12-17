import os

LINE = (
    "In my defense, he flipped me to the cold side at 6:58 — "
    "a fresh pillow restarts the five minutes. "
    "I wasn't keeping him late; I was obeying pillow law."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
