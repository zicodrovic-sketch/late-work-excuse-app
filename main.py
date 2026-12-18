#!/usr/bin/env python3
"""SnoozeShield — App Store description entry.

Writes the entry text to /output/entry.txt (the competition gate path),
falling back to ./output/entry.txt when /output is not writable locally.
"""

import os

ENTRY = """SnoozeShield wakes you for your real commute and, when life wins, writes the excuse you'd send if you weren't sprinting.
• Alarm set from live traffic, weather, and your first meeting
• One-tap excuses by boss type, tone, and minutes late
• Send-ready message with your ETA, no typing while running
Try: "A goose unionized my bus stop. Negotiations concluded; I'm 6 minutes out."
Download SnoozeShield — arrive late, never arrive speechless."""


KEY_BEATS = [
    "SnoozeShield wakes you for your real commute",  # opens with what it does
    "live traffic, weather, and your first meeting",  # concrete alarm inputs
    "One-tap excuses by boss type",  # concrete excuse feature
    "Send-ready message with your ETA",  # concrete send feature
    "A goose unionized my bus stop",  # funny sample excuse as proof
    "Download SnoozeShield",  # closes inviting download
]


def validate(text):
    """Check the gate (1-500 chars, UTF-8) and every judging beat."""
    assert 1 <= len(text) <= 500, f"entry must be 1-500 chars, got {len(text)}"
    text.encode("utf-8")  # gate requires UTF-8
    assert text == text.strip(), "no leading/trailing whitespace"
    first_sentence = text.split(".")[0]
    assert "wakes you" in first_sentence and "excuse" in first_sentence, (
        "core benefit must be obvious in the first sentence"
    )
    assert text.count("•") == 3, "short scannable feature list of three"
    for beat in KEY_BEATS:
        assert beat in text, f"missing key beat: {beat!r}"
    assert text.rstrip().endswith("never arrive speechless."), "fresh closing line"


def write_entry(text):
    """Write to the gate path, falling back to ./output for local runs."""
    for directory in ("/output", "output"):
        try:
            os.makedirs(directory, exist_ok=True)
            path = os.path.join(directory, "entry.txt")
            with open(path, "w", encoding="utf-8") as f:
                f.write(text)
            return path
        except OSError:
            continue
    raise OSError("could not write entry.txt to /output or ./output")


def main():
    validate(ENTRY)
    path = write_entry(ENTRY)
    print(f"wrote {path}: {len(ENTRY)} chars")


if __name__ == "__main__":
    main()
