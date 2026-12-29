"""F11, Chapter 5, fig:ntyp-hedberg. The second proof of Hedberg's theorem.

Two points x and y with a path p above and a path p' below. The constant map kappa sends both to one path, drawn in
the middle and labelled kappa(p) = kappa(p'). A loop at x carries the fixed path kappa(refl_x)^{-1}. The program
checks that the three arcs run from x to y, that p lies above and p' below the middle path, and that the loop is
closed at x and turns once.
"""

import numpy as np

from f11ntyp import arc, mid_arrow, petal, winding
from mhb.figlib import figure

W, H = 4.6, 1.4
X, Y = np.array([1.5, 0.7]), np.array([3.9, 0.7])
P = arc(X, Y, 0.55)
Q = arc(X, Y, -0.55)
K = arc(X, Y, 0.0)
for a in (P, Q, K):
    assert np.allclose(a[0], X) and np.allclose(a[-1], Y)
assert np.all(P[1:-1, 1] > K[1:-1, 1]) and np.all(Q[1:-1, 1] < K[1:-1, 1])
L = petal(X, 180, 0.8, 24)
assert np.allclose(L[0], X) and np.allclose(L[-1], X) and abs(winding(L[:-1], X + np.array([-0.4, 0]))) == 1
assert L[:, 0].min() > 0.3
ALT = ("Two points x and y. A path p runs from x to y above, and a path p prime runs below. In the middle a third path "
       "from x to y, in a third colour, is labelled kappa of p equals kappa of p prime. To the left of x a loop at x "
       "is labelled kappa of refl x, inverse.")


@figure("f11-ntyp-hedberg", size=(W, H), alt=ALT)
def hedberg(c):
    c.view(0, W, 0, H)
    for a, lab, side, col in ((P, "p", "above", "series1"), (Q, "p'", "below", "series2")):
        c.curve(a, color=col, width=0.9)
        mid_arrow(c, a, color=col)
        c.label(a[len(a) // 2], lab, pos=side, color=col, size="scriptsize")
    c.curve(K, color="series3", width=1.1)
    mid_arrow(c, K, color="series3", at=0.8)
    c.label(K[len(K) // 2], r"\kappa(p) = \kappa(p')", pos="above", color="series3", size="scriptsize", halo=True)
    c.curve(L, color="muted", width=0.9)
    mid_arrow(c, L, color="muted", at=0.3)
    c.label(L[len(L) // 2], r"\kappa(\mathrm{ref\mkern1mu l}_x)^{-1}", pos="left", color="muted", size="scriptsize")
    c.point(X, "x", pos="below right", size="scriptsize")
    c.point(Y, "y", pos="right", size="scriptsize")
