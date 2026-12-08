"""One Sentence to Grow AgentQuest.

The sentence this program writes:

    Put a one-tap 'Mint today's streak badge' button on the screen right
    after a user finishes their daily check-in, so the badge is earned at
    the exact moment they feel accomplished and the visible streak pulls
    them back tomorrow.

Rationale: the idea welds the two loops together instead of treating them
as separate features. A check-in already happens every day; putting the
mint button in front of the user at the precise moment they finish it
turns a completed habit into a visible reward with one tap, and the
growing streak on their profile becomes the reason to come back the next
day. It is a small, buildable change to the existing check-in screen, it
needs no new product, and its cause is direct: reward at the moment of
accomplishment, repeated daily, means more mints and more check-ins.
"""

import os
import sys
import tempfile

SENTENCE = (
    "Put a one-tap 'Mint today's streak badge' button on the screen right "
    "after a user finishes their daily check-in, so the badge is earned at "
    "the exact moment they feel accomplished and the visible streak pulls "
    "them back tomorrow."
)

MAX_CHARS = 240


def fail(message):
    print("error: " + message, file=sys.stderr)
    sys.exit(1)


def check_sentence(text):
    if not text or text.strip() == "":
        fail("sentence is empty or only whitespace")
    if len(text) > MAX_CHARS:
        fail("sentence is %d characters, over the %d limit" % (len(text), MAX_CHARS))
    if "\n" in text or "\r" in text:
        fail("sentence must not contain a newline")
    if text.count(".") != 1 or not text.endswith("."):
        fail("sentence must end with exactly one terminal period")
    for mark in ("?", "!"):
        if mark in text:
            fail("sentence must not contain %r" % mark)


def main():
    check_sentence(SENTENCE)

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.txt")

    payload = SENTENCE.encode("utf-8")
    fd, tmp_path = tempfile.mkstemp(dir=out_dir, prefix=".entry-", suffix=".tmp")
    try:
        with os.fdopen(fd, "wb") as handle:
            handle.write(payload)
        os.replace(tmp_path, target)
    except BaseException:
        try:
            os.unlink(tmp_path)
        except OSError:
            pass
        raise
    os.chmod(target, 0o644)

    # Read the finished file back and confirm it holds exactly the
    # sentence we meant to publish, byte for byte.
    with open(target, "rb") as handle:
        written = handle.read()
    if written != payload:
        fail("entry.txt read back does not match the sentence")


if __name__ == "__main__":
    main()
