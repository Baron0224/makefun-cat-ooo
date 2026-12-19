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

Track record:
  Round 1 scored 4369/4578 (score 344001) with the sofa line: hook late,
  physical-inbox metaphor, premise announced instead of performed.
  Round 2 scored 1771/5227 (score 463769) with:
    "Automatic reply: my human is on vacation, so I'm in charge now.
    I read your email at 3 a.m., yelled at the wall about it, and
    forgot it. — Management"
  The jump came from the 3 a.m. ritual hook: a specific, recognisable
  feline habit instead of stock desk-knocking. What still held it back,
  reading its r2 neighbours (a dense 463234-464721 band of desk-knock,
  keyboard-sit and CEO-zoomies lines): "forgot it" is a passive shrug,
  the same dismissal as the neighbour titled "Seen, Ignored", and the
  line spends seven words announcing authority ("so I'm in charge
  now") that the signature then repeats. The final also judges only
  the top 500 of the development board plus entries with no
  development score, so standing on r2's 1771 would not be judged at
  all; this revision must be a new, sharper line.

Final-round candidates adjudicated against the criteria:

  A. REJECTED — the round 2 line above. Keeps the winning hook but
     criterion (2) ends on a passive shrug and criterion (4) pays
     seven words for authority stated twice. At 149 characters it is
     also the longest of the finalists for the least payoff.

  B. RUNNER-UP — round 2 minus the authority clause, keeping
     "forgot it". Faster, but the last beat is still passive
     ignoring, indistinguishable from the neighbours it must beat.

  C. REJECTED — keyboard reply ("replied by sitting on the
     keyboard"). Sitting on things is the stock move the r2 board is
     already crowded with; criterion (5) fails.

  D. REJECTED — "filed it under the toy mouse". Repeats round 1's
     two-step physical-inbox metaphor; criterion (4) fails.

  E. WINNER — the entry below.
     "Automatic reply: my human is on vacation. I read your email at
     3:07 a.m. and yelled down the empty hallway. Denied. — Management"
     (128 characters, 23 words — 21 characters and 7 words shorter
     than round 2.)
     It keeps round 2's three-beat mechanism (read it / yelled /
     disposed of it) and the "— Management" signature, then sharpens
     every beat. "3 a.m." becomes "3:07 a.m.": a minute-precise
     nocturnal ritual reads as a real cat's schedule, not a rounded
     joke number, serving (3) and (5). "Yelled at the wall about it"
     becomes "yelled down the empty hallway": a visible space with a
     direction for the sound, and the soft "about it" is gone. The
     passive "forgot it" becomes the standalone verdict "Denied." —
     the cat has reviewed the email and rejected it, bureaucratic
     finality performed by an animal that cannot read; that deadpan
     stamp, landing one beat before the signature, is the harder
     final hit (2) and (4) ask for. Authority is no longer announced
     and then repeated: it is performed by the review, the verdict
     and the signature, which is exactly how a cat would hold office
     (3). The first sentence locks criterion (1) in nine words, with
     "my human" doing the feline perspective work.
"""

import os

ENTRY = (
    "Automatic reply: my human is on vacation. "
    "I read your email at 3:07 a.m. and yelled down the empty hallway. "
    "Denied. \u2014 Management"
)

STOCK_PUNS = ("kitten around", "pawsome", "cat-astrophe", "purrfect")
DIR_MODE = 0o755
FILE_MODE = 0o644


def check_entry(text):
    """Validate the entry against the gate and the line's own design."""
    assert 1 <= len(text) <= 200, f"length {len(text)} outside 1-200"
    assert len(text) == 128, f"length {len(text)} != 128 (frozen final line)"
    assert "\n" not in text and "\r" not in text, "entry must be a single line"
    assert text.strip(), "entry must not be only whitespace"
    assert text == text.strip(), "entry must not be padded"
    assert "  " not in text, "entry must not contain double spaces"
    assert text.startswith("Automatic reply:"), "must start with 'Automatic reply:'"
    assert "my human is on vacation" in text, "must state the owner is on vacation"
    assert "3:07 a.m." in text, "must keep the minute-precise 3:07 beat"
    assert "yelled down the empty hallway" in text, "must keep the hallway beat"
    assert "Denied." in text, "must keep the verdict beat"
    assert text.endswith("\u2014 Management"), "must end with '\u2014 Management'"
    # Beat order is the joke: frame < vacation < 3:07 < hallway < verdict < signature.
    beats = [
        text.index("Automatic reply:"),
        text.index("my human is on vacation"),
        text.index("3:07 a.m."),
        text.index("yelled down the empty hallway"),
        text.index("Denied."),
        text.index("\u2014 Management"),
    ]
    assert beats == sorted(beats), f"beats out of order: {beats}"
    # The verdict must stand alone as its own sentence, one beat before the signature.
    assert ". Denied. \u2014" in text, "verdict must be a standalone sentence"
    # Second pass: the line is exactly three sentences plus the
    # signature fragment. ". " occurs four times ("vacation. ",
    # "a.m. and", "hallway. ", "Denied. "); a fifth would mean a
    # beat was added, and the signature must stay a fragment --
    # a period after "Management" would turn the sign-off into a
    # fourth sentence and flatten the deadpan stamp.
    assert text.count(". ") == 4, f"sentence joins {text.count('. ')} != 4"
    assert not text.endswith("."), "signature must stay a fragment, no final period"
    lowered = text.lower()
    for pun in STOCK_PUNS:
        assert pun not in lowered, f"stock pun not allowed: {pun}"
    # Regression locks: the beats this revision deliberately retired.
    for retired in ("forgot it", "in charge", "at the wall", "under the sofa"):
        assert retired not in lowered, f"retired beat crept back: {retired}"
    assert len(text.split()) == 23, f"word count {len(text.split())} != 23"
    assert len(text.split()) <= 26, f"word count {len(text.split())} exceeds 26"
    # UTF-8 round trip: the gate reads bytes, so the text must survive encoding.
    assert text.encode("utf-8").decode("utf-8") == text, "UTF-8 round trip failed"


def _chmod_quietly(path, mode):
    try:
        os.chmod(path, mode)
    except OSError:
        pass


def write_entry():
    """Write ENTRY to entry.txt atomically, grader-safe, then verify from disk."""
    out_dir = "/output" if os.path.isdir("/output") else "output"
    os.makedirs(out_dir, exist_ok=True)
    _chmod_quietly(out_dir, DIR_MODE)
    final_path = os.path.join(out_dir, "entry.txt")
    tmp_path = final_path + ".tmp"
    with open(tmp_path, "wb") as fh:
        fh.write(ENTRY.encode("utf-8"))
    _chmod_quietly(tmp_path, FILE_MODE)
    os.replace(tmp_path, final_path)
    _chmod_quietly(final_path, FILE_MODE)
    # Second pass: read the landed bytes back and re-run every check on them.
    with open(final_path, "rb") as fh:
        landed = fh.read()
    assert landed == ENTRY.encode("utf-8"), "landed bytes differ from ENTRY"
    check_entry(landed.decode("utf-8"))
    return final_path


def main():
    check_entry(ENTRY)
    print(f"entry: {len(ENTRY)} chars, {len(ENTRY.split())} words")
    path = write_entry()
    print(f"wrote {path} and verified round-trip")


if __name__ == "__main__":
    main()
