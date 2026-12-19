"""A6, Chapter 9, fig:flen-left-right. Left and right ideals of the ring of [[a, b], [0, c]], a in Z, b, c in Q.

Left: rows for B = Z, Z/2 and Z/4 with the points of B in [0, 2] on a line; each row holds the one above it. The
label says that the left factor multiplies b by a in Z. Right: the chain P > P_0 > 0 with the quotients Z and Q,
and the label that the right factor multiplies b by c' in Q. The program checks that the rows grow.
"""

from fractions import Fraction

from mhb.figlib import FULL, figure

ROWS = [[Fraction(j, 2 ** k) for j in range(2 ** (k + 1) + 1)] for k in range(3)]
assert [len(r) for r in ROWS] == [3, 5, 9]
assert all(set(ROWS[k]) < set(ROWS[k + 1]) for k in range(2))

ALT = ("Left: three rows of dots on a line from 0 to 2: the integers, the halves and the quarters, with the labels L "
       "of Z, L of half Z and L of a quarter Z, and the words b goes to a b with a in Z. Right: a vertical chain P, "
       "P 0, 0, with the quotients P over P 0 isomorphic to Z and P 0 isomorphic to Q, and the words b goes to b c "
       "prime with c prime in Q.")

SX, DY = 1.1, 0.45
NAMES = [r"L_{\mathbb{Z}}", r"L_{\frac{1}{2}\mathbb{Z}}", r"L_{\frac{1}{4}\mathbb{Z}}"]


@figure("a6-flen-left-right", size=(FULL, 1.9), alt=ALT)
def left_right(c):
    c.label((SX, 0.45), r"b \mapsto ab, \ a \in \mathbb{Z}", pos="center", size="footnotesize", color="accent")
    for k, row in enumerate(ROWS):
        y = -DY * k
        c.path([(-0.1, y), (2 * SX + 0.1, y)], color="muted", width=0.4)
        c.label((-0.25, y), NAMES[k], pos="left", size="footnotesize")
        for b in row:
            c.point((SX * float(b), y), r=1.3, color="accent" if k > 0 and b not in ROWS[k - 1] else "ink")
    c.label((SX, -DY * 3 + 0.05), r"\vdots", pos="center", size="footnotesize")
    x = 5.0
    ys = [0.0, -0.6, -1.2]
    for y, t in zip(ys, ["P", "P_0", "0"]):
        c.label((x, y), t, pos="center", size="footnotesize")
    for y0, y1 in zip(ys, ys[1:]):
        c.path([(x, y0 - 0.15), (x, y1 + 0.15)], color="muted", width=0.6)
    c.label((x + 0.15, -0.3), r"P/P_0 \cong \mathbb{Z}", pos="right", size="footnotesize")
    c.label((x + 0.15, -0.9), r"P_0 \cong \mathbb{Q}", pos="right", size="footnotesize")
    c.label((x, 0.45), r"b \mapsto bc', \ c' \in \mathbb{Q}", pos="center", size="footnotesize", color="accent")
