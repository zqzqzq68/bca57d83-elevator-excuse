"""Write this elevator's one-line excuse to /output/entry.txt."""

import os

LINE = (
    "I stopped between floors 11 and 12 because the woman who talks to me "
    "like Siri asked for the penthouse, but faster; ma'am, I am a box on a rope."
)


def main() -> None:
    assert 1 <= len(LINE) <= 160, len(LINE)
    assert "\n" not in LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")
    print(LINE)
    print(len(LINE))


if __name__ == "__main__":
    main()
