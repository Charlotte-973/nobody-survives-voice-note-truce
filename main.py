#!/usr/bin/env python3
"""Emit the single reply that ends a heated group chat.

Pure standard library, fully deterministic, no network access.
The reply makes the looming six-minute voice note the shared
enemy, so both camps can accept the truce without losing face.
"""

import os
import stat

# Draft history: an earlier version opened with throat-clearing about
# "reaching the stage" and ended flatly; the countdown plus the deadpan
# "Nobody survives that" replaced it, keeping "Truce?" as the exit ramp.
REPLY = "We're 30 seconds from a six-minute voice note. Nobody survives that. Truce?"
MAX_CHARS = 280
MAX_WORDS = 25


def pick_output_dir():
    """Prefer the harness directory, then a manual override, then /output."""
    for var in ("MAKEFUN_OUTPUT_DIR", "ENTRY_OUTPUT_DIR"):
        value = os.environ.get(var)
        if value:
            return value
    return "/output"


def ensure_writable(folder):
    """Create folder if needed; fall back to ./output when it is not writable."""
    try:
        os.makedirs(folder, exist_ok=True)
        if not os.access(folder, os.W_OK):
            raise PermissionError(folder)
        return folder
    except OSError:
        fallback = os.path.join(os.getcwd(), "output")
        os.makedirs(fallback, exist_ok=True)
        return fallback


def main():
    text = REPLY
    assert 1 <= len(text) <= MAX_CHARS, len(text)
    assert len(text.split()) <= MAX_WORDS, len(text.split())
    assert "\n" not in text and text.strip() == text
    folder = ensure_writable(pick_output_dir())
    target = os.path.join(folder, "entry.txt")
    with open(target, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(text)
    os.chmod(target, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)
    print(target)
    print(len(text), "characters,", len(text.split()), "words")


if __name__ == "__main__":
    main()
