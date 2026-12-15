"""A2, Chapter 12, fig:wedge-det-volume. The top power of T multiplies e1 ^ e2 by det T.

(a) T = [[1.5, 0.5], [0.25, 1.75]], det T = 2.5: the unit square goes to the parallelogram on T e1 and T e2, with the
same sense of turning. (b) S = [[0.5, 1.5], [1.25, 0.75]], det S = 0.375 - 1.875 = -1.5: the image has area 1.5 and
the turn from S e1 to S e2 is clockwise. The program checks both determinants and that T e1 ^ T e2 = det T e1 ^ e2.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure, style, tint

T = np.array([[1.5, 0.5], [0.25, 1.75]])
S = np.array([[0.5, 1.5], [1.25, 0.75]])
assert abs(np.linalg.det(T) - 2.5) < 1e-12 and abs(np.linalg.det(S) + 1.5) < 1e-12


def wedge(u, v):
    return u[0] * v[1] - u[1] * v[0]


for M in (T, S):
    assert abs(wedge(M[:, 0], M[:, 1]) - np.linalg.det(M)) < 1e-12


def turn(c, a, b, r=0.45):
    t0, t1 = math.atan2(a[1], a[0]), math.atan2(b[1], b[0])
    ts = np.linspace(t0, t1, 40)
    c.path([(r * math.cos(t), r * math.sin(t)) for t in ts], color="accent", width=style.CTRL, arrow="->")


ALT = ("Two panels. In each, the unit square on e1 and e2 is drawn in light grey, and its image parallelogram is "
       "shaded. In the first panel the image is spanned by T e1 = (1.5, 0.25) and T e2 = (0.5, 1.75), has area 2.5, "
       "and a curved arrow turns counterclockwise from T e1 to T e2. In the second the image is spanned by "
       "S e1 = (0.5, 1.25) and S e2 = (1.5, 0.75), has area 1.5, and the curved arrow turns clockwise.")


@figure("a2-wedge-det-volume", size=(FULL, 2.1), panels=2, alt=ALT)
def det_volume(a, b):
    for c, M, name, d in ((a, T, "T", "2.5"), (b, S, "S", "-1.5")):
        c.segment((-0.3, 0), (2.4, 0), color="muted", width=style.CONSTR)
        c.segment((0, -0.3), (0, 2.4), color="muted", width=style.CONSTR)
        c.polygon([(0, 0), (1, 0), (1, 1), (0, 1)], fill=tint("light", 0.6), color="muted", width=style.CONSTR)
        u, v = M[:, 0], M[:, 1]
        c.polygon([(0, 0), u, u + v, v], fill=tint("accent", 0.82), color="ink", width=style.CTRL)
        c.arrow((0, 0), u, label=name + r"e_1", pos="below right" if c is a else "left")
        c.arrow((0, 0), v, label=name + r"e_2", pos="left" if c is a else "below right")
        turn(c, u, v)
        c.label((u + v) / 2 + (0.15, 0.1), r"\det " + name + " = " + d, pos="center", size="footnotesize")
    a.caption = r"$\det T = 2.5$"
    b.caption = r"$\det S = -1.5$"
