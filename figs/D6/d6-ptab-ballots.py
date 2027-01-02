"""D6, Chapter 1, fig:ptab-ballots. The votes A, B, A, C, A, B counted one by one.

The program counts the votes after each step. It checks that A never has fewer votes than B and B never fewer than C,
that the end is 3, 2, 1, and that 16 of the 60 orders of three A, two B and one C have this property.
"""

from itertools import permutations

from mhb.figlib import WIDE, figure, style

VOTES = "ABACAB"


def counts(word):
    out = [(0, 0, 0)]
    for v in word:
        out.append(tuple(n + (v == c) for n, c in zip(out[-1], "ABC")))
    return out


def good(word):
    return all(a >= b >= c for a, b, c in counts(word))


ORDERS = {"".join(p) for p in permutations("AAABBC")}
assert len(ORDERS) == 60 and sum(good(w) for w in ORDERS) == 16 and good(VOTES)
STEPS = counts(VOTES)
assert STEPS[-1] == (3, 2, 1)

ALT = ("Three lines over the six votes A, B, A, C, A, B. The line of A has the heights 0, 1, 1, 2, 2, 3, 3, the line of "
       "B has 0, 0, 1, 1, 1, 1, 2, and the line of C has 0, 0, 0, 0, 1, 1, 1. The lines touch but never cross.")

SX, SY = 0.6, 0.52
SHIFT = (0.03, 0.0, -0.03)     # lines that run together are drawn side by side
COLOR = ("series1", "series2", "series3")


@figure("d6-ptab-ballots", size=(WIDE, 2.3), alt=ALT)
def ballots(c):
    for k in range(7):
        c.segment((k * SX, 0), (k * SX, 3 * SY), color="light", width=style.GRID)
    for h in range(4):
        c.segment((0, h * SY), (6 * SX, h * SY), color="light", width=style.GRID)
        c.label((-0.08, h * SY), str(h), pos="left", size="footnotesize")
    for k, v in enumerate(VOTES):
        c.text(((k + 0.5) * SX, -0.2), v, size="small", color=COLOR["ABC".index(v)])
    for n, name in enumerate("ABC"):
        pts = [(k * SX, s[n] * SY + SHIFT[n]) for k, s in enumerate(STEPS)]
        c.polyline(pts, color=COLOR[n], width=style.CURVE, dash=style.SERIES_DASH[n] if n < 3 else "solid")
        c.points(pts, color=COLOR[n], r=1.6)
        c.text((6 * SX + 0.1, STEPS[-1][n] * SY), name, pos="right", size="small", color=COLOR[n])
