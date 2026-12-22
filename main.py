"""Write the three-hundred-thirty-first reserve one-sentence excuse to /output/entry.txt."""

import os

LINE = (
    "My obituary writer read your text at deadline, told 40 mourners, "
    "and now I'm survived seen."
)


def main():
    assert 1 <= len(LINE) <= 240 and LINE.strip()
    assert LINE.count(".") == 1 and LINE.endswith(".")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
