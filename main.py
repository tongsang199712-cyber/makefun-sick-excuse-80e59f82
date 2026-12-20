import os

LINE = "Sorry boss, I coughed, my back clicked like a stapler, and now I'm folded in half like a lawn chair I can't unfold."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
