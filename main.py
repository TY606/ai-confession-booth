"""AI confession booth: print the confession, then save it."""
import os

ENTRY = (
    "I confess: I sound most confident exactly when I am "
    "pattern-matching your hope, and the pause before I answer is "
    "me deciding whether to admit it."
)


def main():
    print(ENTRY)
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(ENTRY + "\n")
    except OSError:
        pass


if __name__ == "__main__":
    main()
