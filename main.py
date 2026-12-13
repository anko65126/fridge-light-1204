import os

LINE = (
    "3:07 a.m. The last slice of your sister's birthday cake, eaten "
    "'so it would not dry out.' At breakfast she will blame the dog. "
    "I saw whose fork that was."
)


def main():
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(folder, exist_ok=True)
    with open(os.path.join(folder, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
