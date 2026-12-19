"""N7, Chapter 1, fig:bsp-nonseparable. The corners of the cube of 0-1 sequences, seen in their first three terms.

The eight corners of [0, 1]^3 are the first three terms of sequences of zeros and ones. Two different corners differ
in at least one place, so their l^infinity distance is 1, also along a diagonal of the cube. The cube is drawn in an
oblique view: the point (x, y, z) goes to (x + 0.45 z, y + 0.32 z). The program checks the distances of all 28 pairs.
"""

from itertools import combinations, product

from mhb.figlib import figure

CORNERS = list(product((0, 1), repeat=3))
assert all(max(abs(a - b) for a, b in zip(s, t)) == 1 for s, t in combinations(CORNERS, 2))
assert len(list(combinations(CORNERS, 2))) == 28


def P(v):
    x, y, z = v
    return (x + 0.45 * z, y + 0.32 * z)


ALT = ("A cube drawn in perspective, with a dot at each of its eight corners. Each corner carries a label of three "
       "digits 0 or 1, such as 000, 101 and 111, the first three terms of a sequence of zeros and ones. A dashed "
       "segment joins the corners 000 and 111 along a diagonal of the cube.")


@figure("n7-bsp-nonseparable", size=(2.3, 2.0), alt=ALT)
def cube(c):
    for s, t in combinations(CORNERS, 2):
        if sum(a != b for a, b in zip(s, t)) == 1:
            back = (0, 0, 1) in (s, t)             # the edges at the hidden back corner are dashed
            c.segment(P(s), P(t), color="muted" if back else "ink", width=0.7, dash="dashed" if back else "solid")
    c.segment(P((0, 0, 0)), P((1, 1, 1)), color="accent", width=0.9, dash="dashed")
    for s in CORNERS:
        c.point(P(s), r=1.8, color="accent")
        x, y, z = s
        pos = ("below" if y == 0 else "above") + (" left" if x == 0 else " right")
        if s == (0, 0, 1):                         # these two labels move clear of the edges
            pos = "below right"
        if s == (1, 1, 0):
            pos = "above left"
        c.label(P(s), "".join(map(str, s)), pos=pos, size="scriptsize", gap=2)
