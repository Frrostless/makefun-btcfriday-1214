import os

# One exact number, one reason: shorts paying funding into Friday.
LINE = (
    "$49,300 next Friday: perp funding is negative while spot holds "
    "$47,500, so shorts pay to stay short into Friday; covering lifts spot, "
    "wrong under $46,900."
)
assert 1 <= len(LINE) <= 160


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
