"""One line: your Wi-Fi router finally confesses.

Writes the single-sentence confession to /output/entry.txt and
prints it. The joke is built as one deadpan confession: an absurdly
exact nightly cutoff time (11:47), the whispered trigger phrase the
router has learned to listen for, an exact count of endured
cliffhangers (214), and the reversal that the outage was never a
fault at all but a deliberately staged intervention.
"""

import os

TEXT = (
    "I drop your signal at 11:47 every night because that's when "
    "you whisper 'one more episode,' and after 214 cliffhangers, "
    "I stage the intervention."
)


def _self_check():
    # Construction notes: the line must stay a single sentence, so
    # the only full stop is the final one; the colon inside 11:47
    # keeps the exact time from breaking that rule, the quoted
    # whisper supplies the specific trigger, and the 214 cliffhangers
    # figure turns a vague habit into a counted grievance that makes
    # the closing intervention land as planned, not random.
    assert TEXT.endswith(".") and TEXT.count(".") == 1
    assert 1 <= len(TEXT) <= 160
    assert "11:47" in TEXT and "214 cliffhangers" in TEXT
    assert "intervention" in TEXT


def main():
    _self_check()
    print(TEXT)
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(TEXT)
    except OSError:
        pass


if __name__ == "__main__":
    main()
