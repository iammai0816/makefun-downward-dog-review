"""Write the funniest text a dog would send its owner."""

import os

LINE = (
    "Your downward dog is an insult to my whole species: butt up, "
    "arms shaking, zero tail wag. 2/10. Move over, I'll show you "
    "how it's done."
)


def check_line(line: str) -> None:
    """Enforce the gate: one line of 1 to 160 characters."""
    assert 1 <= len(line) <= 160, len(line)
    assert "\n" not in line
    assert line.strip() == line
    assert "downward dog" in line


def main() -> None:
    check_line(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
