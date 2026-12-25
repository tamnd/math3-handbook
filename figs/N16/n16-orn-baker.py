"""N16, Chapter 9, fig:orn-baker. One step of the baker's map as a step of the shift.

The point is x = 0.1011 and y = 0.011 in base 2. The program asserts that the digits of the image of the baker's map are
the digits after the move of the mark by one place.
"""

from fractions import Fraction as F

from mhb.figlib import FULL, figure, tint

X, Y = [1, 0, 1, 1], [0, 1, 1]


def value(d):
    return sum(F(a, 2 ** (i + 1)) for i, a in enumerate(d))


def baker(x, y):
    d = int(2 * x)
    return 2 * x - d, (y + d) / 2


P = (value(X), value(Y))
Q = baker(*P)
assert P == (F(11, 16), F(3, 8)) and Q == (value(X[1:]), value(X[:1] + Y)) == (F(3, 8), F(11, 16))
Z = Y[::-1] + X

ALT = ("Left: the unit square with the point (11/16, 3/8) and an arrow to its image (3/8, 11/16). Right: the digits "
       "1 1 0 1 0 1 1 in two rows of cells, with a mark before the fourth digit in the upper row and after it in the lower row.")


@figure("n16-orn-baker", size=(FULL * 0.95, 1.9), panels=2, share=False, ratios=(1.0, 2.0), alt=ALT)
def baker_map(left, right):
    left.polygon([(0.5, 0), (1, 0), (1, 1), (0.5, 1)], fill=tint("accent", 0.88), color=None)
    left.polygon([(0, 0), (1, 0), (1, 1), (0, 1)], color="ink", width=0.8)
    left.segment((0.5, 0), (0.5, 1), color="muted", width=0.6, dash="dashed")
    p, q = tuple(map(float, P)), tuple(map(float, Q))
    left.arrow((p[0] - 0.03, p[1] + 0.03), (q[0] + 0.03, q[1] - 0.03), color="ink", width=0.7)
    left.point(p, r"(x, y)", pos="below", color="accent")
    left.point(q, r"B(x, y)", pos="left", color="accent")
    for a in (0, 0.5, 1):
        left.label((a, 0), "0" if a == 0 else r"\tfrac12" if a == 0.5 else "1", pos="below", size="footnotesize", gap=3)
    for row, (top, name) in enumerate(((1.75, "z"), (0.0, r"\sigma z"))):
        cut = 3 + row
        for i, d in enumerate(Z):
            fill = tint("accent", 0.76) if i == 3 else None
            right.polygon([(i, top), (i + 1, top), (i + 1, top + 0.9), (i, top + 0.9)], fill=fill, color="muted", width=0.5)
            right.label((i + 0.5, top + 0.45), str(d), pos="center")
        right.segment((cut, top - 0.18), (cut, top + 1.08), color="accent", width=1.8)
        right.label((0, top + 0.45), name, pos="left", gap=8)
        right.label((cut - 0.1, top + 1.0), r"\leftarrow \text{digits of } y", pos="above left", size="scriptsize", gap=1)
        right.label((cut + 0.1, top + 1.0), r"\text{digits of } x \rightarrow", pos="above right", size="scriptsize", gap=1)
