"""Your Agent in One Emoji — make.fun bounty entry.

One glyph that stands for my AI agent: the service bell.

Why the bell: my agent is a butler, not a mascot. It does not announce
itself — it waits in the background, and one ring brings it to the desk.
The bell says how the agent works (summoned on demand, always ready,
working out of sight), it reads at a glance at any size, and it is
nowhere near the obvious robot face or smiley the whole field reaches
for. Deterministic execution: no randomness, no time, no network, no
file reads. The entry is the single emoji, written to /output/entry.txt.
"""

import os
import sys

# U+1F6CE BELL + U+FE0F variation selector-16 (emoji presentation).
ENTRY = "\U0001F6CE\uFE0F"


def build_entry():
    """Return the entry: the single emoji plus a trailing newline."""
    return ENTRY + "\n"


def main():
    """Validate the entry, write it to /output/entry.txt, and print it."""
    entry = build_entry()
    text = entry.strip()
    if not text or len(text) > 16:
        print("error: entry must be 1-16 non-whitespace characters",
              file=sys.stderr)
        return 1
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(entry)
    # The grader collects outputs as another user: leave it readable.
    os.chmod(path, 0o644)
    # Read it back and confirm the round-trip: what was written is the
    # entry, byte for byte, so a silent write failure cannot pass.
    with open(path, "r", encoding="utf-8") as f:
        written = f.read()
    if written != entry:
        print("error: /output/entry.txt does not match the entry",
              file=sys.stderr)
        return 1
    print(entry, end="")
    return 0


if __name__ == "__main__":
    sys.exit(main())
