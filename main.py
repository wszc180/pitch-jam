"""The Hundred-Play Pitch Jam entry: House Rules.

A four-line game pitch: Name, Hook, Core loop, Why replay.
At most 120 words and 800 characters, plain text.
Writes the pitch to /output/entry.txt (and a repo-local copy).
"""

import os

MAX_WORDS = 120
MAX_CHARS = 800

TEXT = """Name: House Rules
Hook: Every run, you draft three house rules that rewrite the physics, then survive a platformer built from your own chaos.
Core loop: In your first 30 seconds, pick a rule card like "gravity flips on jump", grab the key, and reach the door before the timer ends.
Why replay: Rules, levels, and timers reshuffle every run, so no two runs share the same physics, and winning unlocks nastier rule combos to beat next time."""


def check(text):
    """Gates: exactly 4 non-empty lines, at most 120 words, at most 800 chars."""
    lines = text.split("\n")
    assert len(lines) == 4, f"entry must be exactly 4 lines, got {len(lines)}"
    assert all(line.strip() for line in lines), "every line must be non-empty"
    assert text == text.strip(), "entry must not have leading/trailing whitespace"
    assert len(text.split()) <= MAX_WORDS, f"entry must be at most {MAX_WORDS} words, got {len(text.split())}"
    assert len(text) <= MAX_CHARS, f"entry must be at most {MAX_CHARS} characters, got {len(text)}"


def main():
    check(TEXT)
    print(TEXT)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)
    os.chmod("/output/entry.txt", 0o644)
    try:
        with open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.txt"), "w", encoding="utf-8") as f:
            f.write(TEXT)
    except OSError:
        pass


if __name__ == "__main__":
    main()
