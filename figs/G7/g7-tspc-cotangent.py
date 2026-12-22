"""G7, Chapter 5, fig:tspc-cotangent. Level lines of a function in m_p and of a function in m_p^2 near a point of a curve.

X is y = x^2/2 with p = (0, 0). On X, with x as the parameter, f = x + y/3 has a simple zero at p and g = x^2 + 2y^2 has a
double zero. The program checks the numbers of the zeros and that the level lines are correct.
"""

import numpy as np

from mhb.figlib import WIDE, figure, style, tint

f = lambda x, y: x + y / 3
g = lambda x, y: x * x + 2 * y * y
curve = lambda x: x * x / 2
h = 1e-4
assert abs(f(h, curve(h)) / h - 1) < 1e-3 and abs(g(h, curve(h)) / h**2 - 1) < 1e-3
R = 1.25
LEVELS = [k * 0.4 for k in range(-4, 5)]
RADII = [0.5, 0.85, 1.2]
a = np.linspace(0, 2 * np.pi, 121)
ovals = [np.column_stack([r * np.cos(a), r * np.sin(a) / np.sqrt(2)]) for r in RADII]
for r, o in zip(RADII, ovals):
    assert np.allclose(g(o[:, 0], o[:, 1]), r * r)
x = np.linspace(-1.2, 1.2, 61)

ALT = ("Two pictures of the same curve X, a wide arc with its lowest point p. Left: parallel lines cross the curve near p. "
       "Right: ovals with the centre p lie around the point.")


@figure("g7-tspc-cotangent", size=(WIDE * 0.95, 2.0), panels=2, alt=ALT)
def cotangent(left, right):
    for c in (left, right):
        c.view(-1.45, 1.45, -0.95, 1.0)
    for v in LEVELS:
        if abs(v) <= 1.2:
            left.segment((v + 0.28, -0.84), (v - 0.28, 0.84), color="muted" if v else "ink", width=style.CONSTR if v else 0.8)
            assert abs(f(v + 0.28, -0.84) - v) < 1e-12
    for o in ovals:
        right.path(o, color="muted", width=style.CONSTR, closed=True)
    for c in (left, right):
        c.path(np.column_stack([x, curve(x)]), color="accent", width=style.CURVE)
        c.point((0, 0), color="ink")
        c.label((1.2, 0.72), "X", pos="right", color="accent", gap=3)
    left.label((0, 0), "p", pos=-35, gap=5)
    right.label((0, 0), "p", pos="below", gap=3)
    left.label((0.28, -0.84), "f = 0", pos="below", size="footnotesize", gap=2)
    left.caption = r"$f \in \mathfrak{m}_p$"
    right.caption = r"$g \in \mathfrak{m}_p^2$"
