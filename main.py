import os

ENTRY = (
    "I put my phone face-down like a grown-up, flipped it 11 times, "
    "and the dots still teased a text that never premiered."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
