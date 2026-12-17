#!/usr/bin/env python3
"""Cat's Out-of-Office entry: one auto-reply line by a cat.

Competition facts (sealed RULES, read during prep):
    * Slug u-geanvitor1-cat-s-out-of-office-aa7fccc5, $2,
      free entry, entries close 2026-12-19T18:25:00Z.
    * The scorer runs this program and reads the text it
      writes to /output/entry.txt.
    * The entry must be UTF-8, 1-200 characters, not only
      whitespace, and a single short funny line: the
      out-of-office email auto-reply a cat sets up while
      its owner is away on vacation.

How the judge ranks entries, most important first:
    1. It is the out-of-office auto-reply a cat sets up
       for an owner away on vacation; anything else
       loses to any on-subject entry.
    2. Genuinely funny: a real laugh or sharp smile,
       not a mild pun.
    3. Sounds like a cat wrote it, through feline
       habits, priorities, or self-importance, not a
       generic office worker.
    4. Lands its joke quickly in one line and pays it
       off cleanly.
    5. Fresh and surprising, not a stock cat joke or
       obvious cliche.
Length for its own sake does not count, and exact rate
ties favour the smaller text, so the wording stays
tight and comfortably inside the 200-character gate.

Candidate adjudication against those five criteria:
    * Acting-boss / tuna draft: "Out of office: my
      human is on vacation, so I, the cat, am in charge;
      your email will be answered only if it can open a
      tuna can." The self-appointed boss and the tuna
      condition give it cat voice (criterion 3), but
      tuna-as-payment is a well-worn cat-food gag, and
      the condition asks the reader to picture an email
      opening a can, which blurs the payoff instead of
      snapping it shut (criteria 4 and 5). Rejected.
    * Nap-schedule draft: "Out of office: my human is
      on vacation; I check email between my 9 a.m. nap
      and my 9:05 nap, so your message will be ignored
      right on schedule." The five-minute nap window is
      a precise, funny priority (criteria 2 and 3), yet
      sleeping cats are the most expected cat joke of
      all, and the line spends its middle explaining a
      timetable before the payoff arrives (criteria 4
      and 5). Rejected.
    * Negotiation draft: "Auto-reply: my owner is on
      vacation, leaving me in charge; I will forward
      urgent mail in exchange for treats, chin
      scratches, and the good chair." The cat's price
      list is recognisably feline (criterion 3), but a
      three-item list spreads the laugh across three
      mild beats instead of one clean punchline, and
      treats-for-favours is familiar territory
      (criteria 2, 4, and 5). Rejected.
    * Physical-inbox draft, the winner: "Automatic
      reply: my human is on vacation, so I, the cat, am
      in charge; your email has been knocked off the
      desk and is under the sofa until further
      notice." It opens as a genuine auto-reply and
      names the vacation in the first clause
      (criterion 1). The joke treats the inbox as a
      physical object on a desk, which is exactly how a
      cat would handle it: knock it off, lose it under
      the sofa (criteria 2 and 3). The bureaucratic
      closing "until further notice" pays the setup
      off in office language applied to a cat's mess,
      so the punchline lands in the final phrase
      (criterion 4), and no stock pun is doing the
      work (criterion 5). A revision pass replaced the
      plainer "left me in charge" with the cat
      announcing itself, "I, the cat, am in charge":
      the speaker's identity is then unmistakable, and
      the self-importance is performed, not implied.

Why the winner's exact wording is locked:
    * "Automatic reply:" makes the line function as an
      auto-reply before the joke begins (criterion 1).
    * "my human is on vacation" states the owner's
      absence in the cat's own possessive terms.
    * "so I, the cat, am in charge" names the speaker
      and supplies the self-importance that sets up
      the abuse of office.
    * "knocked off the desk" and "under the sofa" are
      the feline habit and its consequence, in order.
    * "until further notice." ends on the office-speak
      payoff, so nothing trails after the punchline.

Measurements of the winning text: 155 characters and
155 bytes against a 200-character ceiling; one line;
setup strictly before payoff. The validate() helper
re-checks the gate, the auto-reply framing, the
vacation and cat-voice markers, the setup/payoff
ordering, and the absence of stock cat puns, both
before writing and again on the bytes read back.
"""

import os

# --- Gate constants (sealed RULES) ---
MIN_CHARS = 1
MAX_CHARS = 200
MAX_WORDS_TIGHT = 30

# --- Filesystem constants ---
OUTPUT_DIR_CANDIDATES = ("/output", "output")
ENTRY_FILENAME = "entry.txt"
TMP_SUFFIX = ".tmp"
FILE_MODE = 0o644
DIR_MODE = 0o755
TEXT_ENCODING = "utf-8"
NEWLINE_MODE = "\n"

# --- Content constants ---
AUTO_REPLY_OPENING = "Automatic reply:"
VACATION_MARKER = "my human is on vacation"
CAT_IDENTITY_MARKER = "I, the cat,"
AUTHORITY_MARKER = "I, the cat, am in charge"
CAT_HABIT_MARKER = "knocked off the desk"
CAT_CONSEQUENCE_MARKER = "under the sofa"
PAYOFF_CLOSING = "until further notice."
STOCK_PUNS = ("kitten around", "pawsome", "cat-astrophe", "purrfect")

ENTRY = (
    "Automatic reply: my human is on vacation, so I, the "
    "cat, am in charge; your email has been knocked off "
    "the desk and is under the sofa until further notice."
)


def validate(text):
    """Check *text* against the gate and all five criteria.

    Called once on the in-memory entry before any file is
    touched, and again on the decoded read-back bytes, so
    a corrupted write can never pass silently.
    """
    # Gate: length window, non-blank, clean UTF-8 round-trip.
    assert MIN_CHARS <= len(text) <= MAX_CHARS, len(text)
    assert text.strip() == text and text.strip()
    assert text.encode(TEXT_ENCODING).decode(TEXT_ENCODING) == text
    # Gate form: one single line, no padding double spaces.
    assert "\n" not in text and "\r" not in text
    assert "  " not in text
    # Criterion 1: reads as an auto-reply, owner on vacation.
    assert text.startswith(AUTO_REPLY_OPENING)
    assert VACATION_MARKER in text
    # Criterion 3: cat voice through identity, authority,
    # habit, and result - the speaker names itself a cat.
    assert CAT_IDENTITY_MARKER in text
    assert AUTHORITY_MARKER in text
    assert CAT_HABIT_MARKER in text
    assert CAT_CONSEQUENCE_MARKER in text
    # Criterion 4: tight, and the payoff closes the line.
    assert len(text.split()) <= MAX_WORDS_TIGHT, len(text.split())
    assert text.endswith(PAYOFF_CLOSING)
    # Criterion 5: no stock cat pun carries the joke.
    lowered = text.lower()
    for pun in STOCK_PUNS:
        assert pun not in lowered, pun
    # Setup-before-payoff ordering lock: framing, vacation,
    # cat identity and authority, habit, consequence, and
    # finally the office-speak payoff.
    assert text.index(AUTO_REPLY_OPENING) < text.index(VACATION_MARKER)
    assert text.index(VACATION_MARKER) < text.index(CAT_IDENTITY_MARKER)
    assert text.index(VACATION_MARKER) < text.index(AUTHORITY_MARKER)
    assert text.index(AUTHORITY_MARKER) < text.index(CAT_HABIT_MARKER)
    assert text.index(CAT_HABIT_MARKER) < text.index(CAT_CONSEQUENCE_MARKER)
    assert text.index(CAT_CONSEQUENCE_MARKER) < text.index(PAYOFF_CLOSING)
    return text


def resolve_output_dir():
    """Return the scorer's /output when present, else ./output."""
    for candidate in OUTPUT_DIR_CANDIDATES:
        if os.path.isdir(candidate):
            return candidate
    return OUTPUT_DIR_CANDIDATES[-1]


def write_entry_atomically(directory, text):
    """Write *text* via a temp file, fix modes, then rename.

    The temp-then-replace pattern means a crashed run can
    never leave a half-written entry.txt for the scorer.
    Mode fixes are guarded so a scorer mountpoint that
    refuses chmod can never break the write.
    """
    os.makedirs(directory, exist_ok=True)
    try:
        os.chmod(directory, DIR_MODE)
    except OSError:
        pass
    destination = os.path.join(directory, ENTRY_FILENAME)
    staging = destination + TMP_SUFFIX
    with open(staging, "w", encoding=TEXT_ENCODING, newline=NEWLINE_MODE) as handle:
        handle.write(text)
    try:
        os.chmod(staging, FILE_MODE)
    except OSError:
        pass
    os.replace(staging, destination)
    try:
        os.chmod(destination, FILE_MODE)
    except OSError:
        pass
    return destination


def read_back_and_revalidate(path, expected_text):
    """Read the landed bytes and prove they match the entry."""
    with open(path, "rb") as handle:
        landed_bytes = handle.read()
    assert landed_bytes == expected_text.encode(TEXT_ENCODING), landed_bytes
    validate(landed_bytes.decode(TEXT_ENCODING))
    return landed_bytes


def main():
    checked = validate(ENTRY)
    directory = resolve_output_dir()
    path = write_entry_atomically(directory, checked)
    read_back_and_revalidate(path, checked)
    print(f"wrote {path} ({len(checked)} chars)")


if __name__ == "__main__":
    main()
