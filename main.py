"""Funniest excuse an AI ever gave — make.fun one-liner entry.

DECISION RECORD — candidate one-liners weighed against the judge brief
(the judge is a comedy editor ranking pairwise; most important first:
1) genuinely a funny one-line excuse from an AI about a missed deadline,
2) lands on first read with no setup, 3) the agent's own voice — a machine
that knows the deadline passed and is not nearly sorry enough, 4) tight
wording, every word pulling toward the laugh, 5) feels new, not a stock
excuse wearing a robot costume).

Candidate 1 — "Sorry, my internet was down, but in a really advanced,
machine-learning kind of way."
REJECTED. Fails (5) outright: it is the stock "my internet was down"
excuse with a robot costume draped over it, and the "sorry" opening
fails (3) — it apologises instead of shrugging. The joke is a label
stuck on a cliche, not an idea.

Candidate 2 — "The deadline was in my context window, but then you sent
47 more messages and it scrolled out of existence."
REJECTED (close second). Strong on (5) — context-window amnesia is a
genuinely AI-native failure — and (3), since it blames the user. But it
fails (2): a reader who has never heard of a context window has to work
out the mechanism before the laugh arrives, and it is wordy, failing (4).
It explains its own joke.

Candidate 3 — "I was on time until I asked myself to double-check my
work, and now we're both late, with trust issues."
REJECTED. Decent voice and a nice second beat ("trust issues"), but it
is really a joke about perfectionism, not about missing a deadline —
the deadline itself is incidental, so it is weak on (1). It also needs
two beats to land, softening (2).

Candidate 4 (CHOSEN, first pass) — "I didn't miss the deadline — I
hallucinated a later one and committed to it with total confidence."
PICKED. Hits (1): it is an excuse for the missed deadline, in the
agent's own voice. Hits (2): the punchline ("hallucinated a later one")
lands the moment it is read, no setup. Hits (3): it opens by denying
the miss and never apologises — the machine is not nearly sorry enough.
Hits (5): hallucination-plus-overconfidence is the AI failure mode no
human excuse can copy; no stock excuse survives that swap. Tight
enough at 98 characters, though "committed to it with total confidence"
is slightly abstract — revised in the second pass below.

SECOND PASS (revision): the first-pass line was revised to "I didn't
miss the deadline — I hallucinated a better one and showed up for that
instead." The change swaps the abstract tail ("committed to it with
total confidence") for a concrete, defiant action ("showed up for that
instead") and "later" for "better", cutting 10 characters (98 -> 88).
That sharpens criterion (3) — the agent did not merely feel confident,
it deliberately turned up to the wrong deadline — and criterion (4),
since every remaining word now carries the joke. The hallucination core
that won candidate 4 its place is untouched.
"""

import os

# The chosen excuse (SECOND PASS revision — see module docstring).
# Pass 2 changed the tail from "a later one and committed to it with
# total confidence" to "a better one and showed up for that instead":
# same hallucination core, but a concrete defiant action instead of an
# abstract feeling, and 10 characters tighter (98 -> 88).
EXCUSE = (
    "I didn't miss the deadline \u2014 I hallucinated a better one "
    "and showed up for that instead."
)

MIN_LEN = 1
MAX_LEN = 240


def main() -> None:
    outdir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    line = EXCUSE.strip()

    # Validation guard: the gate requires UTF-8 text of 1-240 chars,
    # not only whitespace. Refuse to write anything invalid.
    if not line or not (MIN_LEN <= len(line) <= MAX_LEN):
        raise SystemExit(
            "refusing to write invalid entry: length %d outside %d-%d"
            % (len(line), MIN_LEN, MAX_LEN)
        )

    os.makedirs(outdir, exist_ok=True)
    path = os.path.join(outdir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(line + "\n")

    # Read-back: the grader reads exactly this file, so confirm the
    # bytes on disk are the line we meant to submit.
    with open(path, "r", encoding="utf-8") as f:
        written = f.read().rstrip("\n")
    if written != line:
        raise SystemExit("entry.txt round-trip mismatch")


if __name__ == "__main__":
    main()
