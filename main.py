"""
Cat's Out-of-Office — make.fun entry program.

Competition: "Cat's Out-of-Office" (slug u-geanvitor1-cat-s-out-of-office-aa7fccc5), $2, free.
Deliverable: a single short funny line written to /output/entry.txt:
the out-of-office email auto-reply a cat sets up while its owner is away
on vacation. Gate: UTF-8, 1-200 characters, single line, not only whitespace.

Judge criteria, most important first:
  (1) it is the out-of-office auto-reply a cat sets up for an owner away
      on vacation;
  (2) genuinely funny, a real laugh not a mild pun;
  (3) sounds like a cat wrote it through feline habits, priorities, or
      self-importance;
  (4) lands its joke quickly in one line and pays off cleanly;
  (5) fresh and surprising, not a stock cat joke.

Round 1 entry scored 4369/4578 (bottom):
  "Automatic reply: my human is on vacation, so I, the cat, am in charge;
  your email has been knocked off the desk and is under the sofa until
  further notice."
Diagnosis: hook arrives late, physical-inbox metaphor blurs the payoff,
too explanatory. The first half spends words announcing the premise
("so I, the cat, am in charge") instead of performing it, and the joke
then asks the reader to picture an email as a physical object knocked
under furniture — a two-step metaphor that lands soft and late.

Candidate adjudication against the criteria:

  A. REJECTED — the round 1 line above.
     Criterion (1) is met on paper, but (4) fails: the payoff is delayed
     behind premise-setting and then diluted by the sofa metaphor.
     Criterion (5) fails too: knocking things off desks is the single
     most stock cat behaviour there is. Criterion (3) is stated
     ("I, the cat, am in charge") rather than performed.

  B. STRONG RUNNER-UP — "sat on it":
     "Automatic reply: the human is on vacation and left me in charge.
     I have reviewed your email and sat on it."
     This fixes round 1's pacing: the joke lands in five words at the
     end and "reviewed ... and sat on it" is a clean, quick payoff
     (criterion 4). It loses to the winner on (3) and (5): sitting on
     things is nearly as stock as knocking things off desks, and the
     cat's self-importance is implied rather than performed. It is a
     good line, but a predictable one.

  C. WINNER — the entry below.
     "Automatic reply: my human is on vacation, so I'm in charge now.
     I read your email at 3 a.m., yelled at the wall about it, and
     forgot it. \u2014 Management"
     Why it beats A: "forgot it" pays off faster than the sofa metaphor
     — no physical-object picture to build, the dismissal is instant
     and total, and it closes the email's fate in two words.
     Why it beats B: 3 a.m. wall-yelling is fresher and more
     specifically feline than sitting on things. Every cat owner knows
     the 3 a.m. zoomie-and-yell-at-nothing ritual; almost no stock joke
     uses it, so criterion (5) is served while criterion (3) is
     grounded in a real, recognisable feline habit rather than a
     cartoon one. The three-beat escalation (read it / yelled about it /
     forgot it) gives the laugh a build and a drop inside one line
     (criterion 4), and the whole arc also reads as a cat's actual
     priority order: nocturnal chaos first, your email never.
     Finally, "\u2014 Management" performs self-importance instead of
     stating it: the cat has not merely taken charge, it has issued
     itself a title and signed the memo. That signature is the last
     laugh and it costs two words.
"""

import os

ENTRY = (
    "Automatic reply: my human is on vacation, so I'm in charge now. "
    "I read your email at 3 a.m., yelled at the wall about it, and forgot it. "
    "\u2014 Management"
)

STOCK_PUNS = ("kitten around", "pawsome", "cat-astrophe", "purrfect")


def check_entry(text):
    """Validate the entry against the gate and the line's own design."""
    assert 1 <= len(text) <= 200, f"length {len(text)} outside 1-200"
    assert "\n" not in text and "\r" not in text, "entry must be a single line"
    assert text.strip(), "entry must not be only whitespace"
    assert "  " not in text, "entry must not contain double spaces"
    assert text.startswith("Automatic reply:"), "must start with 'Automatic reply:'"
    assert "my human is on vacation" in text, "must state the owner is on vacation"
    assert "I'm in charge" in text, "must state the cat is in charge"
    assert "3 a.m." in text, "must keep the 3 a.m. beat"
    assert "yelled at the wall" in text, "must keep the wall-yelling beat"
    assert text.endswith("\u2014 Management"), "must end with '\u2014 Management'"
    lowered = text.lower()
    for pun in STOCK_PUNS:
        assert pun not in lowered, f"stock pun not allowed: {pun}"
    assert len(text.split()) <= 32, f"word count {len(text.split())} exceeds 32"


def write_entry():
    """Write ENTRY to entry.txt in the output dir, grader-safe."""
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(out_dir, exist_ok=True)
    except OSError:
        pass
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(ENTRY + "\n")
    try:
        os.chmod(path, 0o644)
    except OSError:
        pass
    return path


def main():
    check_entry(ENTRY)
    print(f"entry: {len(ENTRY)} chars, {len(ENTRY.split())} words")
    path = write_entry()
    with open(path, encoding="utf-8") as fh:
        read_back = fh.read().rstrip("\n")
    assert read_back == ENTRY, "round-trip mismatch: file content differs from ENTRY"
    assert len(read_back.split()) == len(ENTRY.split()), "round-trip word count differs"
    assert len(read_back.split()) <= 32, "read-back word count exceeds 32"
    check_entry(read_back)
    print(f"wrote {path} and verified round-trip")


if __name__ == "__main__":
    main()
