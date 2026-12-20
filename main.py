"""Write the funniest text a dog would send its owner."""

import os

LINE = (
    "Your downward dog is an insult to my whole species: butt up, "
    "arms shaking, zero tail wag. 2/10. Move over, I'll show you "
    "how it's done."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
