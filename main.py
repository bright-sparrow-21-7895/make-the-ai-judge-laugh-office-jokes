import os

# One-line office joke for the make.fun "Office Jokes" bounty.
# Kept under the 199-character gate limit; written without a trailing newline.
ENTRY = "The printer and I have an understanding: it jams only when a deadline is watching."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
