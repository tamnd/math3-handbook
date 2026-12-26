"""F9, Chapter 9, fig:itma-opening. Three questions for sets of size aleph_0, between, and of the size of the line."""

from mhb.figlib import FULL, figure, tint

COLS = [(6.4, r"\aleph_0"), (9.2, r"\aleph_1, \aleph_2, \dots"), (12.0, r"2^{\aleph_0}")]
ROWS = ["Do sets of this size have measure zero?",
        "Do so many null sets have a null union?",
        ("Do so many functions have a bound", "at almost all places?")]
ANSWER = [("yes", None), ("not decided in ZFC", "yes under MA"), ("no", None)]
assert len(ROWS) == 3 and len(COLS) == len(ANSWER)

ALT = ("A horizontal line with a mark for aleph_0 at the left, a thick part for aleph_1, aleph_2 and so on in the "
       "middle, and a mark for the continuum at the right. Below are three rows, one for each question. In each row "
       "the left column says yes, the middle column says not decided in ZFC and yes under MA, and the right column "
       "says no.")


@figure("f9-itma-opening", size=(FULL * 0.95, 2.2), alt=ALT)
def opening(c):
    c.segment((COLS[0][0], 0), (COLS[2][0], 0), color="ink", width=0.8)
    c.segment((7.7, 0), (10.7, 0), color="accent", width=2.6)
    for x, name in COLS:
        c.label((x, 0.42), name, pos="center", size="footnotesize")
    c.point((COLS[0][0], 0), r=2.4)
    c.point((COLS[2][0], 0), r=2.4)
    c.polygon([(7.7, -0.35), (10.7, -0.35), (10.7, -4.15), (7.7, -4.15)], color=None, width=0,
              fill=tint("accent", 0.88))
    for k, words in enumerate(ROWS):
        y = -0.95 - 1.3 * k
        lines = (words,) if isinstance(words, str) else words
        for i, line in enumerate(lines):
            c.text((-0.6, y + 0.24 * (len(lines) - 1) - 0.48 * i), line, pos="right", size="footnotesize", gap=0)
        for (x, _), (first, second) in zip(COLS, ANSWER):
            if second is None:
                c.text((x, y), first, size="footnotesize")
            else:
                c.text((x, y + 0.24), first, size="footnotesize")
                c.text((x, y - 0.24), second, size="footnotesize", color="accent")
        if k:
            c.segment((-0.6, y + 0.65), (12.5, y + 0.65), color="muted", width=0.4)
