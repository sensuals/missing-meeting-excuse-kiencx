"""Write the meeting excuse entry: one sentence, sixteen words."""

import os

EXCUSE = (
    "Sorry, I brought the donuts to the wrong floor "
    "and was adopted by Accounting until noon."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(EXCUSE)


if __name__ == "__main__":
    main()
