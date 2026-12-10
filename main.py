# Ember Error Message — the funniest error message for real life
# (make.fun bounty "Funniest Error Message for Real Life Wins").
#
# The entry writes a single line to /output/entry.txt: a self-checkout
# error message. The setup is the phrase every shopper knows by heart —
# "Unexpected item in bagging area" — and the punchline lands on the
# final words: the "item" the machine objects to is your patience, and
# the deadpan system instruction is to remove it and try again. The
# error code SCO-911 reads like a real self-checkout code (SCO =
# self-checkout) and feeds the joke instead of interrupting it. The
# line is a fixed string in this file, so both grading runs write the
# same bytes. One sentence, 19 whitespace-separated tokens (18 words
# plus the em dash), good-natured: it pokes at the
# situation, not at any person.
#
# NOTE: the grader runs main.py OR main.ts at the repository root.
# This entry uses main.py (Python 3.13, standard library only). Never
# remove /output itself — the grader's /output is a mount point; main.py
# creates it if missing and writes only entry.txt inside it.

import os

LINE = (
    "Error SCO-911 \u2014 Unexpected item in bagging area: the item is "
    "your patience, please remove it and try again."
)

# Gate: /output/entry.txt is UTF-8 text of 1 to 180 characters, not only
# whitespace, exactly one line, one sentence, at most 25 words.
assert 1 <= len(LINE) <= 180, len(LINE)
assert LINE.strip() == LINE
assert "\n" not in LINE and "\r" not in LINE
assert LINE.count(".") == 1 and LINE.endswith(".")
assert len(LINE.split()) <= 25, len(LINE.split())

OUTPUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
INPUT_DIR = os.environ.get("MAKEFUN_INPUT_DIR", "/input")

os.makedirs(OUTPUT_DIR, exist_ok=True)
with open(os.path.join(OUTPUT_DIR, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(LINE)
