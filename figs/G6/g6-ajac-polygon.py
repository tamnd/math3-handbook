"""G6, Chapter 7, fig:ajac-polygon. The octagon with the word a1 b1 a1^-1 b1^-1 a2 b2 a2^-1 b2^-1.

A regular octagon with a horizontal lowest side. The word is read counterclockwise from the left end of this side.
Each of the letters a1, b1, a2, b2 has one colour and one dash pattern. The arrow of a side with the exponent -1 points
against the reading direction. The program checks that the gluing makes one point of the eight corners, so that the
surface has 1 vertex, 4 edges and 1 face and the Euler characteristic -2.
"""

import math

from mhb.figlib import FULL, figure

WORD = [("a_1", 1), ("b_1", 1), ("a_1", -1), ("b_1", -1), ("a_2", 1), ("b_2", 1), ("a_2", -1), ("b_2", -1)]
CORNER = [(math.cos(math.radians(-112.5 + 45 * k)), math.sin(math.radians(-112.5 + 45 * k))) for k in range(8)]
STYLE = {"a_1": ("series1", "solid"), "b_1": ("series2", "dashed"), "a_2": ("series3", "solid"),
         "b_2": ("series4", "dashed")}


def ends(k):
    """The corners at the start and at the end of the arrow of the side k."""
    p, q = k, (k + 1) % 8
    return (p, q) if WORD[k][1] == 1 else (q, p)


root = list(range(8))


def find(v):
    while root[v] != v:
        v = root[v]
    return v


for i in range(8):
    for j in range(i):
        if WORD[i][0] == WORD[j][0]:
            for v, w in zip(ends(i), ends(j)):
                root[find(v)] = find(w)
assert len({find(v) for v in range(8)}) == 1 and 1 - 4 + 1 == -2

ALT = ("A regular octagon. From the lowest side counterclockwise its sides are marked a 1, b 1, a 1, b 1, a 2, b 2, "
       "a 2, b 2. In each group of four the first two arrows go counterclockwise and the last two clockwise.")


@figure("g6-ajac-polygon", size=(FULL * 0.5, 2.45), alt=ALT)
def plot(c):
    c.region(CORNER, color="muted", k=0.9)
    for k, (name, _) in enumerate(WORD):
        p, q = (CORNER[j] for j in ends(k))
        color, dash = STYLE[name]
        m = lambda t: (p[0] + t * (q[0] - p[0]), p[1] + t * (q[1] - p[1]))
        c.segment(p, q, color=color, width=1.3, dash=dash)
        c.path([m(0.5), m(0.6)], color=color, width=1.3, arrow="->")
        c.label(m(0.5), name, pos=-90 + 45 * k, color=color, gap=5)
    for p in CORNER:
        c.point(p, r=1.6)
