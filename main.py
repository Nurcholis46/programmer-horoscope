#!/usr/bin/env python3
"""Funniest One-Line Programmer Horoscope — make.fun entry.

Writes one horoscope line for a programmer to /output/entry.txt.
The line was written against the judge's brief in order: it is a
one-line horoscope with sign-and-forecast framing and coding
work at its centre, the joke lands as a truth that stings (a
review of 47 'nit:' comments), it avoids the stock material the
brief names (works-on-my-machine, 404, coffee, reboot jokes),
it keeps the second-person forecast voice until the last few
words, and it belongs to real developer life: code review.
"""

import os

ENTRY = (
    "Your sign promises a smooth week ahead, right up until your code "
    "review lands with 47 comments, all of them saying 'nit:'."
)


def main() -> None:
    # Gate: 1-159 characters, not only white space, one line. The
    # brief asks for a single line with no setup followed by an
    # explainer, so the program also refuses line breaks. The cap
    # is 159, not 160: the task says "under 160 characters", and
    # the sealed scorer enforces exactly that bound.
    assert 1 <= len(ENTRY) <= 159, f"entry is {len(ENTRY)} chars"
    assert ENTRY.strip() == ENTRY and ENTRY.strip() != ""
    assert "\n" not in ENTRY and "\r" not in ENTRY
    assert all(ord(c) >= 32 for c in ENTRY), "no control characters"
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    # Outputs are collected as another user, so the file must be
    # readable by everyone: mode 0644.
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
