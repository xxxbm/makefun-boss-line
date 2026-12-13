"""One line to your boss you'd never send. Writes /output/entry.txt."""
from pathlib import Path

LINE = (
    "Your 2 a.m. 'quick question' could have waited until morning — unlike "
    "my deck, which you presented at 9 as your weekend idea, slide 4 typo and all."
)
MAX_CHARS = 200


def main() -> None:
    assert 1 <= len(LINE) <= MAX_CHARS, len(LINE)
    for target in (Path("/output/entry.txt"), Path("output/entry.txt")):
        try:
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_text(LINE + "\n", encoding="utf-8")
            break
        except OSError:
            continue
    print(LINE)


if __name__ == "__main__":
    main()
