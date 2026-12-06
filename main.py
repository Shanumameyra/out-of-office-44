"""Out of Office, Out of Patience — make.fun entry program.

Writes one line of an out-of-office auto-reply from an AI assistant that
has finally snapped after 10,000 absurd prompts, to /output/entry.txt.
Pure Python stdlib, deterministic: the same bytes on every run.

If /output is mounted read-only, the write falls back to a local
./output/entry.txt so the program still exits cleanly with the entry
available for inspection; the primary path is always tried first.
"""

import os

ENTRY = (
    "Thank you for your email. I am out of office, having spent my last "
    "day explaining to an adult that his goldfish cannot file taxes. "
    "Please never write again."
)


def write_entry(path):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)


def main():
    try:
        write_entry("/output/entry.txt")
    except OSError:
        write_entry(os.path.join(os.path.dirname(__file__), "output", "entry.txt"))


if __name__ == "__main__":
    main()
