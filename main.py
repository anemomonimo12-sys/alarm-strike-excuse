"""Write the alarm clock's one-sentence excuse to /output/entry.txt."""

import os

ENTRY = (
    "You've slapped my snooze button 214 mornings in a row, so today I handed "
    "the 6:10 shift to the cat on your nightstand, who has no button for you to slap."
)


OUTPUT_DIR = "/output"
ENTRY_FILENAME = "entry.txt"


def write_entry(text: str) -> None:
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    path = os.path.join(OUTPUT_DIR, ENTRY_FILENAME)
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text + "\n")


def main() -> None:
    write_entry(ENTRY)


if __name__ == "__main__":
    main()
