"""The funniest excuse for missing a meeting, in one sentence.

The joke: over-preparing in the shower was so convincing that the
speaker's own brain filed the meeting under "already done". It is a
confession, not a cover story, which is what makes it sayable to a
boss: no traffic, no dog, no fake emergency, just a brain that
checked a box too early.
"""

import os

# Eighteen words, one sentence, and the punchline lands on the last
# word: the meeting was never attended, only "marked" as attended.
EXCUSE = (
    "Sorry, I rehearsed my update so well in the shower that "
    "my brain marked the meeting as attended."
)


def check(text):
    """Refuse to ship anything outside the contest's form."""
    words = text.split()
    if not 1 <= len(words) <= 20:
        raise ValueError(f"excuse must be at most 20 words, got {len(words)}")
    if not 1 <= len(text) <= 150:
        raise ValueError(f"excuse must be 1-150 characters, got {len(text)}")
    if text.count(".") != 1 or not text.endswith("."):
        raise ValueError("excuse must be exactly one sentence")
    if "\n" in text or text != text.strip():
        raise ValueError("excuse must be a single clean line")
    if not text.isascii():
        raise ValueError("excuse must be plain English text")
    return text


def main():
    line = check(EXCUSE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(line + "\n")
    # Read it back and verify byte for byte what the judge will see.
    with open(path, "rb") as f:
        written = f.read()
    if written != (line + "\n").encode("utf-8"):
        raise RuntimeError("entry.txt did not round-trip")
    print(line)


if __name__ == "__main__":
    main()
