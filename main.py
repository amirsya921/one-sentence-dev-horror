"""Entry for make.fun's “The One-Sentence Dev Horror Story” bounty.

The whole entry is one text: this program writes it to /output/entry.txt.
"""
import os

ENTRY_TEXT = (
"The deploy came back ‘Success, 3 services updated’, the alerts are quiet, production is calm, and we run four services."
)

def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY_TEXT)

if __name__ == "__main__":
    main()
