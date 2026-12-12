#!/usr/bin/env python3
"""The Houseplant's Long Memory, v2 upgrade.

Competition: u-namduong-dev1809-the-houseplant-s-long-memory-8627eb47
Gate: /output/entry.txt, UTF-8, 1-200 chars, one line, non-blank.
Judge criteria, most important first:
  1. One line spoken by a houseplant to the person who forgot to
     water it, passive-aggressive, clearly about being neglected.
  2. Passive aggression through courtesy, backhanded concern or
     polite disappointment rather than an open complaint.
  3. One concrete piece of plant life making the guilt specific.
  4. A single line, no setup, no explanation of the joke.
  5. The plant's own weary, pointed voice.

Why v2 changes angle (eval-frameworks: slice by criterion, never
aggregate): v1 ("By all means, take your time: I've been keeping
count of the days in fallen leaves.", 83 chars) fell from round 1
316/2737 to round 2 643/3727. Sliced against the criteria, v1 is
sound on 1 and 4, but its courtesy ("take your time") is generic,
its concrete detail is a metaphor (days counted in leaves) rather
than a physical fact, and its ledger angle is the obvious one a
fuller field also reaches for. v2 therefore does not polish the
ledger; it replaces it with a scene: the owner treated as a guest
in their own home, and dry soil that literally cracked.

Copywriter method: 25 fresh candidates (winners hide in 15-25),
clarity over cleverness, then a 5-pass edit cutting about 25%.
 1. No need to apologize; the dust and I have become very close.
 2. Please do not trouble yourself now, the wilting is nearly done.
 3. Thank you for the independence; my roots drink memories now.
 4. I would not dream of interrupting you for something like water.
 5. Do not worry about me, brown is a perfectly respectable colour.
 6. Lovely to see you; I had begun to think I was part of the lease.
 7. Take another week, my last green leaf enjoys the suspense.
 8. I saved you a seat; it is the dry patch beside my pot.
 9. How thoughtful to visit the corner you abandoned me in.
10. No rush at all: I have exactly three green leaves left for
    keeping score.
11. Please, forget me again: I still have a few leaves left to
    mark the occasion.
12. Do come back when convenient; I will keep the brown leaves as
    a bookmark of your last visit.
13. I would hate to be a burden, so I have quietly stopped growing.
14. Thank you for thinking of me eventually; the fallen leaves
    kept your place.
15. Please do not fuss now; my leaves curled into a thank-you
    note sometime last week.
16. How kind of you to visit; my soil cracked with excitement
    sometime last Tuesday.
17. No need to hurry back; I have saved my last green leaf to
    wave at you.
18. I am sure the watering can misses you as much as I do.
19. Do take your time returning; I have arranged my fallen
    leaves by date.
20. What a surprise to see you; the spider in my pot sends regards.
21. Please accept my apologies for dying so visibly in your home.
22. I have learned so much about drought, thanks entirely to you.
23. How generous of you to let me experience the desert indoors.
24. No need to explain; my roots already heard the silence.
25. Whenever you are ready, I will be here, slightly less of me.

Head-to-head gate, v2 finalist (16, edited) vs v1, by criterion:
 1. Tie: both are one neglected houseplant note, no open complaint
    about watering named in either.
 2. v2 wins: "How kind of you to stop by" demotes the owner to a
    casual visitor in their own home, a sharper backhanded courtesy
    than v1's generic permission to take time.
 3. v2 wins: cracked soil is a physical, checkable fact of thirst,
    and "sometime around Tuesday" dates it; v1's counting days in
    fallen leaves is a metaphor the reader must decode.
 4. Tie: both single line, no setup, nothing explained; v2 does
    not spend words restating the premise.
 5. v2 wins: "cracked with excitement" literalises a polite idiom
    in the plant's weary voice, and the vague date is the long
    memory of the title, fraying exactly as a neglected plant's
    would. First differing criterion is 2, and v2 also takes 3
    and 5, so the gate is decisive, not marginal.

First draft (candidate 16, before the editing passes, 109 chars):
    "How very kind of you to stop by for a visit: my soil cracked
    with excitement sometime around Tuesday morning."
Second pass (5-pass edit, genuine re-edit): "very" and "for a
visit" only soften the demotion, so both go; "Tuesday morning"
claims a precision the joke does not want, because the sting is
that the plant can no longer date its own neglect, so it becomes
"sometime around Tuesday". 109 chars cut to 84, about 23%, and
the punchline still lands on the final word, "Tuesday". The
writer below was restructured in the same pass: validation is a
table of named checks evaluated in gate order, and the write is
a separate step that only runs on a clean table.
"""

import os
import sys

NOTE = (
    "How kind of you to stop by: my soil cracked with excitement "
    "sometime around Tuesday."
)


def gate_checks(text):
    return [
        ("non-blank", bool(text.strip())),
        ("single line", "\n" not in text and "\r" not in text),
        ("1-200 chars", 1 <= len(text) <= 200),
        ("utf-8 encodable", _encodable(text)),
    ]


def _encodable(text):
    try:
        text.encode("utf-8")
    except UnicodeEncodeError:
        return False
    return True


def write_entry(text, path="/output/entry.txt"):
    failed = [name for name, ok in gate_checks(text) if not ok]
    if failed:
        print("gate failed: " + ", ".join(failed), file=sys.stderr)
        return 1
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(text)
    print("%d chars written to %s" % (len(text), path))
    return 0


def main():
    return write_entry(NOTE.strip())


if __name__ == "__main__":
    main()
