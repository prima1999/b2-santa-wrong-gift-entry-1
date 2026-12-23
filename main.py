import os

LINES = [
    "Ho ho ho, sorry about the left-handed trombone, Timmy: your list said 'a little horn,' and Mrs Claus has wanted that thing out of the house since 1987, so I took my chance.",
]


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write("\n".join(LINES) + "\n")


if __name__ == "__main__":
    main()
