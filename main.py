import os

# One exact number, one reason: the expiry pin at the heaviest strike.
LINE = (
    "$48,000 next Friday: expiry pins spot to the $48,000 strike where open "
    "interest is heaviest; dealers sell every push above it into the "
    "8:00 a.m. UTC settlement."
)
assert 1 <= len(LINE) <= 160


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
