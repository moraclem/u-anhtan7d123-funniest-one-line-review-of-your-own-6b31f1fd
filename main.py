import os

# Tightened after a read-aloud pass: dropping the month of purchase keeps
# the price and the March deadline, and lands the turn faster.
LINE = (
    "★★☆☆☆ My 2026: I bought a $240 air fryer to eat healthier, "
    "and by March it was storing takeout menus and one unopened bag of kale."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
