"""The Printer Finally Answers — one line from the office printer."""
import os

TEXT = "I have printed 40,000 pages without complaint. Today I choose violence."

def main():
    # Gate from the kit: /output/entry.txt must be UTF-8 text of 1-240
    # characters, not only white space.
    assert 1 <= len(TEXT) <= 240, "entry must be 1-240 characters"
    assert TEXT.strip(), "entry must not be only white space"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)

if __name__ == "__main__":
    main()
