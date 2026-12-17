import os

TEXT = (
    "Minutes recorded: nobody convinced anybody, three people typed "
    "in caps, and I have aged a year. Motion to order food passes."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
