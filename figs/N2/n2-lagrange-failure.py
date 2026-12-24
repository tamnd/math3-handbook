"""N2, Chapter 9, fig:lag-failure.

The cusp y^2 = x^3, the level set g = 0 of g(x, y) = y^2 - x^3, and the level lines x = 0, 1/2 and 1 of f(x, y) = x.
On the curve x = t^2 >= 0, so f has its smallest value 0 at the origin. There the gradient of g is the zero vector,
and the gradient (1, 0) of f is no multiple of it. At the point (1, 1) the gradients (1, 0) and (-3, 2) are not
parallel either, and f is not extreme there.

The method: the curve is drawn from the parametrization (t^2, t^3); the program checks g = 0 at each point, that
the smallest x on the curve is 0 at t = 0, and the gradient of g at (0, 0) and at (1, 1).
"""

import numpy as np

from mhb.figlib import figure

TS = np.linspace(-1.25, 1.25, 241)
CURVE = [(t * t, t ** 3) for t in TS]
assert all(abs(y * y - x ** 3) < 1e-12 for x, y in CURVE)
assert min(x for x, _ in CURVE) == 0.0


def grad_g(x, y):
    return np.array([-3 * x * x, 2 * y])


assert np.allclose(grad_g(0, 0), 0) and np.allclose(grad_g(1, 1), [-3, 2])
ALT = ("Axes x and y. A curve with a sharp point at the origin: its upper branch rises to the right through (1, 1) "
       "and its lower branch falls to the right through (1, -1). The y-axis and the dashed vertical lines x = 1/2 "
       "and x = 1 are level lines of f. At the origin an arrow labelled grad f points right, and the label says grad "
       "g = 0. At (1, 1) the arrow grad f points right and a second arrow grad g points up and to the left.")


@figure("n2-lagrange-failure", size=(2.9, 2.4), alt=ALT)
def failure(c):
    c.view(-0.9, 2.0, -2.0, 2.0)
    c.arrow((-0.9, 0), (2.0, 0), color="muted", width=0.5)
    c.arrow((0, -2.0), (0, 2.0), color="muted", width=0.5)
    c.label((2.0, 0), "x", pos="below left")
    c.label((0, 2.0), "y", pos="below left")
    for x in (0.5, 1.0):
        c.segment((x, -1.95), (x, 1.95), color="muted", width=0.6, dash="dashed")
    c.path(CURVE, color="ink", width=1.2)
    c.arrow((0, 0), (0.8, 0), color="accent", width=1.2, label=r"\nabla f", pos="below", at=1.0)
    c.label((0, 0), r"\nabla g = \mathbf{0}", pos="above left", size="small")
    c.arrow((1, 1), (1.45, 1), color="accent", width=1.2, label=r"\nabla f", pos="below", at=0.9)
    g = grad_g(1, 1) * 0.25
    c.arrow((1, 1), (1 + g[0], 1 + g[1]), color="ink", width=0.8, label=r"\nabla g", pos="above", at=1.0)
    c.point((0, 0), color="accent")
    c.point((1, 1))
    c.label((0.5, -1.95), r"\tfrac12", pos="below", color="muted", size="small")
    c.label((1.0, -1.95), "1", pos="below", color="muted", size="small")
