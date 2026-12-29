"""F11, Chapter 3, fig:eqvt-triangle. The triangle law of a half adjoint equivalence at a point x.

On the left, in A, the path eta(x) goes from g(f(x)) to x. On the right, in B, two paths go from f(g(f(x))) to
f(x): the image ap_f(eta(x)) above and eps(f(x)) below, and the region between them is shaded as the 2-path
tau(x). The program builds the two paths of B as quadratic Bézier curves with the same ends, checks the ends,
checks that the upper curve stays above the lower one between the ends, and closes the region from the upper
curve and the reversed lower curve.
"""

import numpy as np

from mhb.figlib import figure

W, H = 5.0, 2.0


def bezier(p0, p1, p2, n=50):
    t = np.linspace(0, 1, n)[:, None]
    p0, p1, p2 = (np.asarray(p, float) for p in (p0, p1, p2))
    return (1 - t) ** 2 * p0 + 2 * (1 - t) * t * p1 + t ** 2 * p2


GFX, X = np.array([0.4, 0.8]), np.array([1.7, 0.8])
ETA = bezier(GFX, (1.05, 1.5), X)
FGFX, FX = np.array([3.0, 0.9]), np.array([4.6, 0.9])
UP = bezier(FGFX, (3.8, 1.8), FX)
DOWN = bezier(FGFX, (3.8, 0.0), FX)
assert np.allclose(ETA[0], GFX) and np.allclose(ETA[-1], X)
assert np.allclose(UP[0], DOWN[0]) and np.allclose(UP[-1], DOWN[-1])
assert np.allclose(UP[:, 0], DOWN[:, 0]) and np.all(UP[1:-1, 1] > DOWN[1:-1, 1])
REGION = np.vstack([UP, DOWN[::-1]])
ALT = ("Two parts. On the left, in A, a curved path labelled eta of x goes from the point g of f of x to the point "
       "x. An arrow labelled f leads to the right part. There, in B, two curved paths go from the point f of g of f "
       "of x to the point f of x: the upper one is labelled ap f of eta of x, the lower one epsilon of f of x. The "
       "region between them is shaded and labelled tau of x.")


@figure("f11-eqvt-triangle", size=(W, H), alt=ALT)
def triangle(c):
    c.view(0, W, 0, H)
    c.region(REGION, color="series3")
    c.curve(ETA, color="series1", width=1.0)
    c.path([ETA[30], ETA[32]], color="series1", width=0.8, arrow="->")
    c.curve(UP, color="series1", width=1.0)
    c.path([UP[30], UP[32]], color="series1", width=0.8, arrow="->")
    c.curve(DOWN, color="series2", width=1.0)
    c.path([DOWN[30], DOWN[32]], color="series2", width=0.8, arrow="->")
    c.point(GFX, "g(f(x))", pos="below")
    c.point(X, "x", pos="below")
    c.point(FGFX, "f(g(f(x)))", pos="left")
    c.point(FX, "f(x)", pos="right")
    c.label(ETA[25], r"\eta(x)", pos="above", color="series1", size="footnotesize")
    c.label(UP[25], r"\mathrm{ap}_f(\eta(x))", pos="above", color="series1", size="footnotesize")
    c.label(DOWN[25], r"\varepsilon(f(x))", pos="below", color="series2", size="footnotesize")
    c.label((3.8, 0.9), r"\tau(x)", pos="center", size="footnotesize")
    c.arrow((2.0, 1.25), (2.45, 1.25), color="muted", width=0.7)
    c.label((2.225, 1.25), "f", pos="above", color="muted", size="footnotesize")
    c.label((0.1, 1.75), "A", pos="right", size="footnotesize", color="muted")
    c.label((2.75, 1.75), "B", pos="right", size="footnotesize", color="muted")
