"""F11, Chapter 2, fig:pths-conjugation. Transport of a loop q at x along p : x = y is the loop (p^-1 • q) • p.

The composite is drawn a little apart from its pieces: back along p above it, around a loop wider than q, and forth
along p below it. The program builds it with the concatenation of sampled paths, checks that it is a loop at y, and
that it turns around the centre of q once, as q does.
"""

import numpy as np

from f11pths import bezier, loop, mid_arrow, trans, winding
from mhb.figlib import figure

W, H = 3.8, 1.9
X, Y = np.array([1.5, 0.95]), np.array([3.45, 0.95])
CQ, RQ = np.array([0.95, 0.95]), 0.55
p = bezier(X, (2.15, 1.3), (2.8, 0.6), Y)
q = loop(CQ, RQ, X)
t = np.linspace(0, 1, len(p))[:, None]
bump = 0.22 * np.sin(np.pi * t) * np.array([0, 1])
back = p[::-1] + bump
forth = p - bump
k = 1.2
wide = loop(X + k * (CQ - X), k * RQ, X)
conj = trans(trans(back, wide), forth)
assert np.allclose(conj[0], Y) and np.allclose(conj[-1], Y)
assert winding(q[:-1], CQ) == 1 and winding(conj[:-1], CQ) == 1
ALT = ("A point x with a loop q around a circle to its left, and a path p from x to a point y on the right. A dashed "
       "curve starts at y, runs back above p to x, around a circle a little wider than q, and forth below p to y; it "
       "is labelled p inverse composed with q, composed with p.")


@figure("f11-pths-conjugation", size=(W, H), alt=ALT)
def conjugation(c):
    c.view(0, W, 0, H)
    c.curve(conj, color="series2", width=0.8, dash="dashed")
    mid_arrow(c, back, color="series2", at=0.45)
    mid_arrow(c, forth, color="series2", at=0.55)
    c.curve(q, color="series1", width=0.9)
    mid_arrow(c, q, color="series1", at=0.5)
    c.label(q[len(q) // 2], "q", pos="right", color="series1", size="footnotesize", gap=3.0)
    c.curve(p, color="ink", width=0.9)
    mid_arrow(c, p, at=0.5)
    c.label(p[len(p) // 2], "p", pos="below", size="footnotesize", gap=2.0)
    c.point(X, "x", pos="below right", gap=4.0)
    c.point(Y, "y", pos="right")
    c.label((2.5, 1.62), r"(p^{-1} \bullet q) \bullet p", pos="center", color="series2", size="footnotesize")
