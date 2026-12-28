import os

LINE = (
    "Jeff Buckley's 'Hallelujah' — I keep rewinding to the breath before "
    "the final verse, where the guitar hesitates and the song feels like "
    "it is deciding whether to forgive anyone."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
