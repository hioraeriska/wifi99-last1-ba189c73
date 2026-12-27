import os

EXCUSE = (
    "At 99% I gave your last 1% to 4B \u2014 2,314 GB of your cousin's "
    "crypto mining was enough; they renamed me RentDue and changed "
    "the password."
)


def main():
    assert 1 <= len(EXCUSE) <= 180 and "\n" not in EXCUSE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(EXCUSE)


if __name__ == "__main__":
    main()
