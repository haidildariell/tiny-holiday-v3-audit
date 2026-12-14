"""Tiny Holiday for Today entry.

One line, at most 140 characters: a tiny holiday anyone can do today.
"""

NAME = "Tiny Map Morning"
CELEBRATION = (
    "Sketch your street from memory on the back of an envelope, "
    "then go check how wrong you were."
)
LIMIT = 140


def compose(name, celebration):
    """Join the holiday name and its celebration into the entry line."""
    return f"{name}: {celebration}"


LINE = compose(NAME, CELEBRATION)


def check(line, limit=LIMIT):
    """Validate the entry: a single line within the character limit."""
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if not line.strip():
        raise ValueError("entry must not be empty")
    if len(line) > limit:
        raise ValueError(f"entry is {len(line)} characters, over the {limit} limit")
    return line


def save_best_effort(path, text):
    """Write text to path, ignoring failures (read-only sandboxes etc.)."""
    try:
        with open(path, "w", encoding="utf-8") as handle:
            handle.write(text + "\n")
    except OSError:
        pass


def main():
    line = check(LINE)
    save_best_effort("/output/entry.txt", line)
    save_best_effort("entry.txt", line)
    print(line)


if __name__ == "__main__":
    main()
