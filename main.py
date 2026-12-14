import os

# One exact number, one reason: the liquidation shelf under spot.
LINE = (
    "$45,600 next Friday: $47,400 holds a dense long-liquidation shelf; one "
    "hourly close under it forces market sells into thin bids, wrong above "
    "$48,300."
)
assert 1 <= len(LINE) <= 160


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
