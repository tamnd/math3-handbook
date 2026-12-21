"""G2, Chapter 9, fig:pmap-perspectivity. A projective map as two perspectivities.

A, B, C lie on the line l and A', B', C' on the line m. The axis n passes through P = A'B . AB' and Q = A'C . AC'. The
perspectivity from A' maps l onto n, and the perspectivity from A maps n onto m. The program checks that the product
maps A, B, C to A', B', C' (thm:pmap-perspectivity-product).
"""

import numpy as np

from mhb.figlib import figure


def h(p):
    return np.array([p[0], p[1], 1.0])


def join(p, q):
    return np.cross(h(p), h(q))


def cut(line1, line2):
    v = np.cross(line1, line2)
    return v[:2] / v[2]


A, B, C = (np.array([x, 0.0]) for x in (0.0, 1.3, 2.4))
A2, B2, C2 = (np.array([x, 1.6 - 0.25 * x]) for x in (0.4, 1.8, 3.4))
P = cut(join(A2, B), join(A, B2))
Q = cut(join(A2, C), join(A, C2))
n = join(P, Q)
for X, X2 in ((A, A2), (B, B2), (C, C2)):
    Y = cut(join(A2, X), n)               # the first perspectivity, centre A'
    Z = cut(join(A, Y), join(A2, C2))     # the second one, centre A
    assert np.allclose(Z, X2)
NA = cut(join(A2, A), n)

ALT = ("Two lines: l at the bottom with points A, B, C, and m above it with points A', B', C'. A third line n, in "
       "colour, crosses between them. Lines from A' go through B and C, and lines from A go through B' and C'. "
       "Each line from A' meets the matching line from A on n.")


@figure("g2-pmap-perspectivity", size=(4.2, 2.2), alt=ALT)
def persp(c):
    c.segment(A - (0.4, 0), C + (0.5, 0), width=0.8)
    c.segment(A2 - 0.25 * (B2 - A2) / 1.4, C2 + 0.25 * (C2 - B2) / 1.6, width=0.8)
    pts = sorted([P, Q, NA], key=lambda p: p[0])
    d = pts[-1] - pts[0]
    c.segment(pts[0] - 0.25 * d, pts[-1] + 0.25 * d, color="series3", width=1.2)
    for X in (B, C):
        c.segment(A2, X, color="series1", width=0.6)
    for X in (B2, C2):
        c.segment(A, X, color="series2", width=0.6)
    c.segment(A, A2, color="muted", width=0.6)
    c.label(C + (0.5, 0), r"\ell", pos="right")
    c.label(C2 + 0.25 * (C2 - B2) / 1.6, "m", pos="right")
    c.label(pts[-1] + 0.25 * d, "n", pos="right", color="series3")
    for p, nm in ((A, "A"), (B, "B"), (C, "C")):
        c.point(p, nm, pos="below")
    for p, nm in ((A2, "A'"), (B2, "B'"), (C2, "C'")):
        c.point(p, nm, pos="above")
    c.point(P, "P", pos="above", color="series3", halo=True)
    c.point(Q, "Q", pos="below", color="series3")
