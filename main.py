import os

LINE = "I ran the tests in a parallel branch — they passed in every timeline except this one."

assert 1 <= len(LINE) <= 140 and LINE.strip()


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
