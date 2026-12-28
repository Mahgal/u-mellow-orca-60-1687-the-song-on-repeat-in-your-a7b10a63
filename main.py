#!/usr/bin/env python3
"""Entry: The Song on Repeat in Your Headphones the Longest.

Gate (from the official kit): /output/entry.txt must be UTF-8
text of 1 to 200 characters, not only white space. The judge
rewards a real, specific song kept on repeat the longest, a
concrete replay detail only a repeat listener would know, an
instantly relatable loop, and an honest unadorned voice.

The line below is built from beats, each beat answering one
criterion, and the self-test audits every beat so the entry
cannot silently drift off the brief:

  song      a real, named song, not a bare famous title alone
  duration  how long it has lived on repeat, in seasons
  replay    the exact second that gets pressed again
  detail    the small sound at that second, heard up close
  landing   why it never left the loop, in plain words

Deterministic, standard library only. Paper-free, no network.
"""

import os
import sys

# The beats, in the order the listener lives them: the song
# first, then the years, then the second that pulls the thumb
# back, then the breath inside that second, then the reason
# the loop never broke.
BEATS = [
    ("song", "Fleetwood Mac's 'Dreams'"),
    ("duration", "has looped in my headphones three winters;"),
    ("replay", "I replay 0:42"),
    ("detail", "for Stevie's breath before 'thunder only happens when it's raining,'"),
    ("landing", "and it still lands like weather."),
]

LIMIT = 200


def compose(beats=BEATS):
    """Join the beats into the single entry line."""
    return " ".join(text for _name, text in beats)


def audit(line):
    """Return a list of problems; empty means the line is fit."""
    problems = []
    if not line.strip():
        problems.append("line is only white space")
    if len(line) > LIMIT:
        problems.append(f"line is {len(line)} characters, over {LIMIT}")
    if "\n" in line or "\r" in line:
        problems.append("line is not one line")
    # Every beat must survive composition, in order.
    cursor = 0
    for name, text in BEATS:
        found = line.find(text, cursor)
        if found < 0:
            problems.append(f"beat {name!r} missing or out of order")
        else:
            cursor = found + len(text)
    # The judge's first criterion: a named song and a concrete
    # replay moment, not vague praise.
    for token in ("Dreams", "headphones", "replay", "0:42"):
        if token not in line:
            problems.append(f"missing concrete detail {token!r}")
    # No review-speak, no hype.
    for hype in ("masterpiece", "iconic", "timeless classic", "greatest"):
        if hype in line.lower():
            problems.append(f"hype word {hype!r} present")
    return problems


def output_path():
    """Where the harness wants entry.txt, with local fallbacks."""
    directory = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if directory:
        return os.path.join(directory, "entry.txt")
    if os.path.isdir("/output") and os.access("/output", os.W_OK):
        return "/output/entry.txt"
    return os.path.join(os.path.dirname(os.path.abspath(__file__)),
                        "entry.txt")


def write_entry():
    line = compose()
    problems = audit(line)
    if problems:
        raise SystemExit("entry fails its own audit: " + "; ".join(problems))
    path = output_path()
    os.makedirs(os.path.dirname(path) or ".", exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(line + "\n")
    return path, line


def selftest():
    line = compose()
    problems = audit(line)
    assert not problems, problems
    assert compose() == line, "composition is not deterministic"
    assert 1 <= len(line) <= LIMIT
    # The audit must actually bite: break the line three ways.
    assert audit(""), "audit missed an empty line"
    assert audit("x" * (LIMIT + 1)), "audit missed an over-long line"
    assert audit("a nice song I like a lot"), "audit missed a vague line"
    print(f"selftest ok: {len(line)}/{LIMIT} characters")
    print(line)
    return 0


def main(argv):
    if "--selftest" in argv:
        return selftest()
    path, line = write_entry()
    print(f"wrote {path} ({len(line)} characters)")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
