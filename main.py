"""Write the alarm clock's one-sentence excuse to /output/entry.txt."""

import os

ENTRY = (
    "You've slapped my snooze button 214 mornings in a row, so today I handed "
    "the 6:10 shift to the cat on your nightstand, who has no button for you to slap."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
