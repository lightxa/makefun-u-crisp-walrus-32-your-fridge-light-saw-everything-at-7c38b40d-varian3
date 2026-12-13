"""Fridge light one-liner: cold pepperoni slice, blamed on the brother who moved out."""

import os

LINE = (
    "I saw you eat the last cold pepperoni slice at 3 a.m. "
    "mumbling 'crust doesn't count'; at breakfast you'll blame "
    "your brother, who moved out in June."
)


def validated_line():
    line = LINE.strip()
    if not line:
        raise ValueError("entry line is empty")
    if len(line) > 160:
        raise ValueError(f"entry line is {len(line)} characters, over 160")
    return line


def main():
    line = validated_line()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(line + "\n")


if __name__ == "__main__":
    main()
