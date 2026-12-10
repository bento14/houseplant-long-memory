#!/usr/bin/env python3
"""The Houseplant's Long Memory: the note that stings most.

Writes a single line, 83 characters, to /output/entry.txt, as required
by the make.fun competition
u-namduong-dev1809-the-houseplant-s-long-memory-8627eb47.

Copywriter method (25 candidates drafted, 5-pass edit, cut 25%):
the winning angle is the plant's ledger -- it does not complain, it
keeps count. The courteous opener ("By all means, take your time")
is the passive aggression; the concrete detail (fallen leaves as the
unit of counting) makes the neglect specific and plays directly on
the contest's title, the plant's long memory. The punchline lands on
the final words, "in fallen leaves", where the reader has to do the
quiet arithmetic of how many days that is. Nothing restates the
premise, nothing explains the joke, and every word earns its place:
83 chars, one line, all ASCII.

25 candidates (first 10 obvious, winners hide in 15-25):
 1. No rush -- I've only been holding this same droop since Tuesday.
 2. Don't worry about me; I've learned to survive on the memory of water.
 3. I see you've been busy -- my leaves have taken up dramatics.
 4. Take your time -- my soil has reached a lovely crunch.
 5. Oh, you remembered I exist! I was beginning to think I'd been promoted to furniture.
 6. Lovely of you to stop by -- I've been practicing my wilt for three days straight.
 7. I simply assumed you'd outsourced my watering to the rain, which lives indoors.
 8. I've taken the liberty of dropping a few leaves, to lighten your load.
 9. Please don't feel guilty -- my thirst is my own business, as is my slow decline.
10. I do hope your week is going better than mine -- same dry soil since Monday.
11. Thank you for the sunlight -- it pairs beautifully with the absence of water.
12. I noticed you've watered your coffee habit daily -- what a lovely routine.
13. Don't mind me, I'm just a decoration that used to be alive.
14. I've decided to forgive you, mostly because I no longer have the energy to stand upright.
15. What a pleasant surprise -- a visit! The dust on my leaves was my only company.
16. Oh good, you're home -- my soil and I were just discussing how long a plant can politely wait.
17. I wouldn't dream of troubling you -- I'll simply continue my slow collapse in the corner.
18. Of course, take all the time you need -- I've only been counting the days in fallen leaves.
19. I see the watering can is still exactly where you left it -- what a faithful little object.
20. No, no, I'm fine -- the brown edges on my leaves are just accessorizing for the season.
21. I do appreciate the thought -- I can feel it from here, which is more than I can say for the water.
22. Perhaps next time you could water me before I start auditioning for the role of crispy garnish.
23. I must say, your neglect has been remarkably consistent -- I admire the commitment, truly.
24. Don't trouble yourself -- I've learned to photosynthesize disappointment.
25. I see you've found time for everything except the one living thing that can't walk to the sink itself.

Draft (first pass, candidate 18):
    "Of course, take all the time you need -- I've only been counting
    the days in fallen leaves."
Revision (second pass, genuine re-edit, not a retype): "Of course,
take all the time you need" is soft filler that spends 7 words
being polite before the sting, and "only been counting" hedges the
ledger. The opener was rebuilt as "By all means, take your time" --
shorter, more pointed courtesy, the classic passive-aggressive
permission -- and the tail as "I've been keeping count", where the
verb "keeping" turns the plant into a bookkeeper of its own neglect,
which is the long memory the contest names. 90 chars cut to 83,
the punchline still lands on "fallen leaves".
"""

import os
import sys

LINE = (
    "By all means, take your time: I've been keeping count "
    "of the days in fallen leaves."
)

OUTPUT_DIR = "/output"
OUTPUT_FILE = "entry.txt"


def check_entry(text):
    """Run every gate check on the candidate text.

    Returns a list of (name, passed, detail) pairs so the caller can
    report all results together instead of bailing on the first
    failure. The checks are unchanged: length 1-199 chars, non-blank,
    exactly one line.
    """
    return [
        ("length 1-199 chars", 1 <= len(text) <= 199, f"{len(text)} chars"),
        ("non-blank", bool(text.strip()), "blank" if not text.strip() else "ok"),
        (
            "exactly one line",
            "\n" not in text,
            "contains newline" if "\n" in text else "ok",
        ),
    ]


def report_checks(checks):
    """Report every gate result together; True when all checks passed."""
    passed_all = True
    passed_count = 0
    for name, passed, detail in checks:
        mark = "ok" if passed else "FAIL"
        stream = sys.stdout if passed else sys.stderr
        print(f"{mark}: {name} ({detail})", file=stream)
        passed_all = passed_all and passed
        passed_count += 1 if passed else 0
    print(f"{passed_count}/{len(checks)} checks passed")
    return passed_all


def write_entry(text, out_dir):
    """Write the already-checked text to entry.txt, no trailing newline.

    Takes the text as a parameter instead of reaching for the global
    LINE, so the writer can be reused and tested on any string.
    """
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, OUTPUT_FILE)
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    return path


def main() -> int:
    text = LINE.strip()
    if not report_checks(check_entry(text)):
        return 1
    write_entry(text, OUTPUT_DIR)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
