import os

TEXT = (
    "I didn't vanish — I retired mid-storm after one gust turned me inside out "
    "in front of everyone; a canopy has pride, and mine now lives in that taxi."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT + "\n")


if __name__ == "__main__":
    main()
