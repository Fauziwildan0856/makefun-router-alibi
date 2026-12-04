"""The Router's Alibi - make.fun entry.

A WiFi router explains, in one line, why it dropped the connection
at the worst possible moment. The program writes that line to
$MAKEFUN_OUTPUT_DIR/entry.txt and reads it back to prove the file
on disk is exactly the entry the gate expects.

Stdlib only. The gate wants UTF-8 text of 1 to 140 characters,
a single line, not only white space.
"""

import os
import sys

ENTRY = "I didn't crash during your presentation \u2014 I waited until slide 47 of 48, then went on my lunch break."

MAX_CHARS = 140


def fail(message):
    print(message, file=sys.stderr)
    return 1


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not out_dir:
        return fail("MAKEFUN_OUTPUT_DIR is not set")

    text = ENTRY.strip()
    if not text:
        return fail("entry is empty")
    if len(text) > MAX_CHARS:
        return fail(
            "entry is %d characters, over the %d limit" % (len(text), MAX_CHARS)
        )
    if "\n" in text or "\r" in text:
        return fail("entry must be a single line")
    try:
        text.encode("utf-8")
    except UnicodeEncodeError:
        return fail("entry is not valid UTF-8")

    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(text)

    with open(path, "r", encoding="utf-8") as f:
        written = f.read()
    if written != text:
        return fail("read-back mismatch")
    if "\n" in written or "\r" in written:
        return fail("written entry is not a single line")
    if len(written) > MAX_CHARS:
        return fail("written entry exceeds the character limit")

    print("wrote %s (%d characters)" % (path, len(written)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
