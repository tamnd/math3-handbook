"""G7, Chapter 9, fig:blw-cremona. The quadratic Cremona transformation as three blow-ups and three contractions.

The hexagon has the sides E_i and L_i with the classes (0; -1, 0, 0) and (1; 0, 1, 1) and their permutations. The program
checks that each side has the self-intersection number -1, that neighbours have the product 1, and other sides 0.
"""

import numpy as np

from mhb.figlib import FULL, figure, style


def dot(a, b):
    return a[0] * b[0] - sum(u * v for u, v in zip(a[1:], b[1:]))


# The sides in the order of the angle of their normal: 30, 90, ..., 330 degrees.
SIDES = [("L_1", (1, 0, 1, 1)), ("E_3", (0, 0, 0, -1)), ("L_2", (1, 1, 0, 1)), ("E_1", (0, -1, 0, 0)),
         ("L_3", (1, 1, 1, 0)), ("E_2", (0, 0, -1, 0))]
for i in range(6):
    for j in range(6):
        d = min((i - j) % 6, (j - i) % 6)
        assert dot(SIDES[i][1], SIDES[j][1]) == {0: -1, 1: 1, 2: 0, 3: 0}[d]

unit = lambda deg: np.array([np.cos(np.radians(deg)), np.sin(np.radians(deg))])
ALT = ("Left: a triangle with the corners p_1, p_2 and p_3. Middle: a hexagon with the sides L_1, E_3, L_2, E_1, L_3 and E_2, and a "
       "row of four numbers at each side. Right: a triangle upside down whose corners come from the sides L_1, L_2 and "
       "L_3. Arrows named sigma and tau go from the hexagon to the two triangles.")


@figure("g7-blw-cremona", size=(FULL, 2.3), alt=ALT)
def cremona(c):
    D, T, H = 3.55, 1.0, 1.0
    for x, turn, corner, side, other in ((-D, 0, "series2", "series1", "L"), (D, 180, "series1", "series2", "E")):
        o = np.array([x, -0.0])
        P = [o + T * unit(a + turn) for a in (210, 330, 90)]
        for i in range(3):
            j, k = (i + 1) % 3, (i + 2) % 3
            c.segment(tuple(P[j]), tuple(P[k]), color=side, width=style.CURVE)
        for i, a in enumerate((210, 330, 90)):
            c.point(tuple(P[i]), f"p_{i + 1}", pos=a + turn, color=corner, r=2.4)
    V = [H * unit(60 * i) for i in range(6)]
    for i, (name, cl) in enumerate(SIDES):
        p, q = V[i], V[(i + 1) % 6]
        col = "series1" if name[0] == "L" else "series2"
        c.segment(tuple(p), tuple(q), color=col, width=1.6)
        a = 30 + 60 * i
        c.label(tuple((p + q) / 2), name, pos=a + 180, color=col, gap=3)
        c.label(tuple((p + q) / 2), "(" + str(cl[0]) + "; " + ", ".join(map(str, cl[1:])) + ")", pos=a, size="scriptsize",
                gap=3)
    c.arrow((-1.75, 0), (-2.55, 0), color="ink")
    c.label((-2.15, 0), r"\sigma", pos="above")
    c.arrow((1.75, 0), (2.55, 0), color="ink")
    c.label((2.15, 0), r"\tau", pos="above")
