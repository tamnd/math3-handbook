"""F2, Chapter 4, fig:psc-countermodel. The truth table of the assumptions p -> q and q and the conclusion p. The row
p = 0, q = 1 makes both assumptions true and the conclusion false: it is a countermodel.

The program computes the table and checks that exactly one row makes the assumptions true and the conclusion false.
"""

import itertools

from mhb.figlib import figure

ROWS = list(itertools.product((1, 0), repeat=2))


def imp(a, b):
    return max(1 - a, b)


def line(r):
    p, q = r
    return [p, q, imp(p, q), q, p]


BAD = [r for r in ROWS if line(r)[2] == 1 and line(r)[3] == 1 and line(r)[4] == 0]
assert BAD == [(0, 1)] and ROWS.index(BAD[0]) == 2

ALT = ("A truth table with the columns p, q, then the assumptions p implies q and q, then the conclusion p. The rows "
       "are 1 1, 1 0, 0 1 and 0 0. The third row, p equal to 0 and q equal to 1, is marked: both assumptions have the "
       "value 1 and the conclusion has the value 0. It is labelled countermodel.")


@figure("f2-psc-countermodel", size=(2.9, 1.35), alt=ALT)
def countermodel(c):
    W, H = (2.9 - 0.12) * 2.54, (1.35 - 0.12) * 2.54
    c.view(0, W, 0, H)
    xs = [0.4, 1.0, 2.1, 3.1, 4.2]
    heads = ["p", "q", r"p \to q", "q", "p"]
    top, dy = H - 0.75, 0.48
    for x, h in zip(xs, heads):
        c.label((x, top), h, pos="center", size="small")
    c.segment((0.05, top - dy / 2), (4.6, top - dy / 2), color="ink", width=0.4)
    for x in (1.45, 3.65):
        c.segment((x, top + dy / 2), (x, top - 4.5 * dy), color="muted", width=0.4)
    for i, r in enumerate(ROWS):
        y = top - (i + 1) * dy
        bad = r in BAD
        col = "accent" if bad else "ink"
        if bad:
            c.rounded_rect(0.1, y - dy / 2 + 0.05, 4.55, y + dy / 2 - 0.05, 0.1, color="accent", width=0.5)
            c.text((4.75, y), "countermodel", pos="right", size="small", color="accent", gap=0)
        for x, b in zip(xs, line(r)):
            c.label((x, y), str(b), pos="center", size="small", color=col)
    c.text((2.55, H - 0.2), "assumptions", pos="center", size="footnotesize", color="muted")
    c.text((4.2, H - 0.2), "conclusion", pos="center", size="footnotesize", color="muted")
