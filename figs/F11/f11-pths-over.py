"""F11, Chapter 2, fig:pths-over. A path over a path p from u to v in a family P.

The base A is a band at the bottom with a path p from x to y. The fibres P(x) and P(y) stand over x and y. The lift
of p from u ends at p_*(u) in P(y). A path over p from u to v is a path from p_*(u) to v in P(y); the figure draws it
as the short path in the fibre and also as one curve from u to v over p. The program checks that both curves lie
over p sample by sample, that both start at u in P(x), and that p_*(u) and v lie in P(y).
"""

import numpy as np

from f11pths import bezier, mid_arrow
from mhb.figlib import figure

W, H = 3.8, 2.3
BASE = (0.15, 0.65)
FIB = (0.95, 2.05)
X, Y = (0.85, 0.38), (3.0, 0.42)
p = bezier(X, (1.6, 0.6), (2.3, 0.2), Y)
t = np.linspace(0, 1, len(p))
U = 1.2
lift = np.stack([p[:, 0], U + 0.25 * np.sin(np.pi * t) + 0.05 * t], axis=1)
over = np.stack([p[:, 0], U + 0.5 * np.sin(np.pi * t) + 0.55 * t ** 2], axis=1)
PU, V = lift[-1], over[-1]
fib = np.stack([np.full(20, Y[0]), np.linspace(PU[1], V[1], 20)], axis=1)
assert np.allclose(lift[:, 0], p[:, 0]) and np.allclose(over[:, 0], p[:, 0])
assert np.allclose(lift[0], over[0]) and np.isclose(lift[0, 0], X[0])
assert np.isclose(PU[0], Y[0]) and np.isclose(V[0], Y[0]) and V[1] > PU[1] + 0.3
assert all(FIB[0] < h < FIB[1] for h in np.concatenate([lift[:, 1], over[:, 1]]))
ALT = ("At the bottom a grey band, the base A, with a path p from x to y. Above it a lighter band, the family P, "
       "with the fibre P of x over x and the fibre P of y over y drawn as vertical lines. A dashed curve, the lift "
       "of p, runs from the point u in P of x to the point p star of u in P of y. A short path in the fibre P of y "
       "runs up from p star of u to a point v. A solid curve, the path over p, runs from u to v.")


@figure("f11-pths-over", size=(W, H), alt=ALT)
def over_path(c):
    c.view(0, W, 0, H)
    x0, x1 = 0.3, W - 0.3
    c.region([(x0, BASE[0]), (x1, BASE[0]), (x1, BASE[1]), (x0, BASE[1])], color="muted", k=0.75)
    c.region([(x0, FIB[0]), (x1, FIB[0]), (x1, FIB[1]), (x0, FIB[1])], color="muted", k=0.9)
    for (fx, _), name in ((X, "P(x)"), (Y, "P(y)")):
        c.segment((fx, FIB[0]), (fx, FIB[1]), color="ink", width=0.6)
        c.label((fx, FIB[1]), name, pos="above", size="footnotesize")
        c.segment((fx, BASE[1] + 0.05), (fx, FIB[0] - 0.05), color="muted", width=0.4, dash="dotted")
    c.curve(p, color="ink", width=0.8)
    mid_arrow(c, p)
    c.label(p[len(p) // 2], "p", pos="above", size="footnotesize")
    c.point(X, "x", pos="left")
    c.point(Y, "y", pos="right")
    c.curve(lift, color="series2", width=0.8, dash="dashed")
    mid_arrow(c, lift, color="series2")
    c.curve(fib, color="series2", width=0.9)
    mid_arrow(c, fib, color="series2", at=0.6)
    c.curve(over, color="series1", width=0.9)
    mid_arrow(c, over, color="series1")
    c.point(lift[0], "u", pos="left")
    c.point(PU, "p_*(u)", pos="right", color="series2")
    c.point(V, "v", pos="right", color="series1")
    c.label((x1, BASE[0] + 0.03), "A", pos="above left", size="footnotesize")
    c.label((x1, FIB[0] + 0.03), "P", pos="above left", size="footnotesize")
