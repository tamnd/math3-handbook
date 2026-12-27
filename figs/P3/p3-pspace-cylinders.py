"""P3, Chapter 1, fig:pspace-cylinders. The cylinder set "a head first and a tail third" in two models.

Above, the tree of three tosses, with 1 for a head; each leaf has probability 1/8, and the leaves 100 and 110 of the
cylinder are in the accent. Below, the unit interval cut into the eight dyadic intervals of level 3; the leaf with
the digits d1 d2 d3 sits over [0.d1d2d3, 0.d1d2d3 + 1/8). The cylinder becomes [1/2, 5/8) and [3/4, 7/8), of total
length 1/4 = 2/8. The program checks the match of leaves and intervals.
"""

from fractions import Fraction as Fr

from mhb.figlib import FULL, figure

PATTERN = (1, None, 0)
LEAVES = [format(j, "03b") for j in range(8)]
HIT = [s for s in LEAVES if all(p is None or int(s[i]) == p for i, p in enumerate(PATTERN))]
assert HIT == ["100", "110"]
IV = {s: (Fr(int(s, 2), 8), Fr(int(s, 2) + 1, 8)) for s in LEAVES}
assert sum(IV[s][1] - IV[s][0] for s in HIT) == Fr(1, 4)

ALT = ("A binary tree of three levels with eight leaves labelled 000 to 111, each with probability 1/8. The leaves "
       "100 and 110 are in the accent. Below the tree the unit interval is cut into eighths, and a short mark under "
       "each leaf points to its eighth. The intervals from 1/2 to 5/8 and from 3/4 to 7/8 are thick and in the "
       "accent.")

W = 8.0      # the leaves sit at the midpoints of the eighths, scaled to [0, W]


def nx(level, j):
    return (j + 0.5) * W / 2 ** level


@figure("p3-pspace-cylinders", size=(FULL, 2.4), aspect="auto", alt=ALT)
def cylinders(c):
    top = 4.0
    for level in range(3):
        for j in range(2 ** level):
            for d in (0, 1):
                k = 2 * j + d
                prefix = format(k, f"0{level + 1}b")
                on = any(s.startswith(prefix) for s in HIT)
                c.segment((nx(level, j), top - level), (nx(level + 1, k), top - level - 1),
                          color="accent" if on else "muted", width=1.2 if on else 0.5)
    for level in range(4):
        for j in range(2 ** level):
            c.point((nx(level, j), top - level), r=1.2)
    for j, s in enumerate(LEAVES):
        col = "accent" if s in HIT else "ink"
        c.text((nx(3, j), top - 3.25), s, pos="below", color=col, size="footnotesize")
        c.segment((nx(3, j), top - 3.75), (nx(3, j), 0.15), color="muted", width=0.4, dash="dashed")
    c.segment((0, 0), (W, 0), width=0.6)
    for j in range(9):
        c.tick((j, 0), (0, 1), length=3)
    for j, t in [(0, "0"), (4, r"\tfrac12"), (6, r"\tfrac34"), (8, "1")]:
        c.label((j, 0), t, pos="below", size="footnotesize", gap=3)
    for s in HIT:
        lo, hi = IV[s]
        c.segment((float(lo) * W, 0), (float(hi) * W, 0), color="accent", width=3.0)
    c.text((-0.2, top - 3.25), r"$\tfrac18$ each", pos="left", size="footnotesize")
