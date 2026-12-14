import os

# One exact number, one reason: ETF desks hedging the call wall into the close.
LINE = (
    "$49,850 next Friday: ETF desks hedging the $48,000 call wall buy into "
    "the 4:00 p.m. ET close, and a thin book lets that flow lift spot; wrong "
    "under $47,200."
)
assert 1 <= len(LINE) <= 160


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
