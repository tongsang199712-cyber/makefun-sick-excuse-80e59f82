import os

LINE = "Sorry boss, I coughed and something in my back clicked like a stapler — now I walk like a folding chair."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
