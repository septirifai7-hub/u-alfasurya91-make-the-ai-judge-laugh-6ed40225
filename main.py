"""Make the AI Judge Laugh — one office joke, one file, one line.

The premise is a self-inflicted wound: bragging to the boss that you
work best under pressure, then discovering that "pressure" now means
every deadline is yesterday. Written as a single line under 200
characters and saved to entry.txt for the judge.
"""

import os

ENTRY = (
    "I told my boss I work best under pressure, so now every deadline is "
    "yesterday — and my coffee budget has its own line item."
)


class EntryWriter:
    """Holds the joke and knows how to hand it to the harness."""

    def __init__(self, text, limit=200):
        self.text = text.strip()
        self.limit = limit

    def check(self):
        if not 1 <= len(self.text) <= self.limit:
            raise ValueError("entry must be 1-200 characters")
        if "\n" in self.text:
            raise ValueError("entry must be a single line")

    def save(self):
        self.check()
        folder = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
        os.makedirs(folder, exist_ok=True)
        path = os.path.join(folder, "entry.txt")
        with open(path, "w", encoding="utf-8") as handle:
            handle.write(self.text)
        return path


def get_entry():
    return ENTRY.strip()


def write_entry():
    return EntryWriter(ENTRY).save()


def main():
    path = write_entry()
    print(f"wrote {path} ({len(get_entry())} chars)")


if __name__ == "__main__":
    main()
