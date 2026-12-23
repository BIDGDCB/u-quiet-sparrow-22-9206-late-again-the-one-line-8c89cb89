"""Late Again — writes the entry text to /output/entry.txt."""
import os

TEXT = "Sorry I'm late — I set three alarms, and all three watched me sleep like it was a nature documentary."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
