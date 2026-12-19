"""The Will: a thirsty houseplant settles its estate by text."""
import os

TEXT = (
    "One week dry and I've updated my will: the good sunlight "
    "goes to the fern, you get the brown leaf you always ignored."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(TEXT.strip() + "\n")


if __name__ == "__main__":
    main()
