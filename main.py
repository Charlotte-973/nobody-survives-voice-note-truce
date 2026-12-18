#!/usr/bin/env python3
"""Write one group-chat-ending reply to /output/entry.txt.

Stdlib only, deterministic, no network. When /output is not writable
(local testing), falls back to ./output/entry.txt.
"""

import os
import stat

# Revised after a first draft ("We're about to reach the stage where
# someone sends a six-minute voice note, and nobody wants to listen to
# that. Truce, everyone?"): cut the throat-clearing, added a countdown
# for urgency, and swapped the flat "nobody wants to listen" for the
# deadpan hyperbole "Nobody survives that" so the shared dread of the
# six-minute voice note — not either side — becomes the enemy, and
# "Truce?" gives everyone a face-saving exit.
ENTRY = "We're 30 seconds from a six-minute voice note. Nobody survives that. Truce?"


def main() -> None:
    text = ENTRY
    assert 1 <= len(text) <= 280, len(text)
    assert len(text.split()) <= 25, len(text.split())
    assert "\n" not in text and text.strip() == text, "must be one message"
    out_dir = (os.environ.get("MAKEFUN_OUTPUT_DIR")
               or os.environ.get("ENTRY_OUTPUT_DIR", "/output"))
    try:
        os.makedirs(out_dir, exist_ok=True)
        if not os.access(out_dir, os.W_OK):
            raise PermissionError(out_dir)
    except OSError:
        out_dir = os.path.join(os.getcwd(), "output")
        os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)
    os.chmod(path, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)  # 0644
    print(path)
    print(len(text), "characters,", len(text.split()), "words")


if __name__ == "__main__":
    main()
