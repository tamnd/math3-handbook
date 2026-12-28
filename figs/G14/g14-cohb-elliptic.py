"""G14, Chapter 8, fig:cohb-elliptic. A smooth cubic with O and P, and the number h^0(O_E(P - O)) over the curve E."""

import numpy as np

from mhb.figlib import FULL, figure

A, B = -1.0, 1.0                      # y^2 = x^3 + Ax + B, with one real component
assert 4 * A**3 + 27 * B**2 > 0
ROOT = min(r.real for r in np.roots([1, 0, A, B]) if abs(r.imag) < 1e-9)


def height(x):
    return np.sqrt(np.maximum(x**3 + A * x + B, 0))


s = np.linspace(0, 1, 90) ** 2
X = ROOT + (1.95 - ROOT) * s
CURVE = np.concatenate([np.stack([X[::-1], height(X[::-1])], axis=1), np.stack([X, -height(X)], axis=1)])
O = (1.3, float(height(1.3)))
P = [(x, float(e * height(x))) for x, e in ((0.1, 1), (-0.9, 1), (-0.9, -1), (0.4, -1))]
assert all(abs(y * y - x**3 - A * x - B) < 1e-9 for x, y in [O, *P])

ALT = ("Left: a smooth cubic curve E with the point O, a point P and three hollow circles for other positions of P. Right: the curve E is "
       "drawn as a closed ring. Over all points of the ring except O the value is 0. Over O a dot stands at height 1.")


@figure("g14-cohb-elliptic", size=(FULL, 2.6), alt=ALT)
def elliptic(c):
    c.polyline(CURVE, color="ink", width=1.3)
    c.label((1.95, -2.2), "E", pos="right", size="small")
    c.point(O, color="series2", r=3.0)
    c.label(O, "O", pos="right", size="small", color="series2")
    for k, p in enumerate(P):
        c.point(p, color="series1", r=2.8, hollow=k > 0)
    c.label(P[0], "P", pos="above", size="small", color="series1")
    t = np.linspace(0, 2 * np.pi, 121)
    m, a, b, y0 = 6.2, 2.1, 0.75, -1.2
    ring = np.stack([m + a * np.cos(t), y0 + b * np.sin(t)], axis=1)
    c.polyline(ring, color="series1", width=1.6)
    q = (m + a * np.cos(-1.0), y0 + b * np.sin(-1.0))
    top = (q[0], q[1] + 2.1)
    c.segment(q, top, color="muted", width=0.8, dash="dashed")
    c.point(q, color="series1", r=3.0, hollow=True)
    c.point(top, color="series1", r=3.0)
    c.label((q[0], q[1] - 0.1), "O", pos="below", size="small", color="series2")
    c.label((top[0] + 0.1, top[1]), "1", pos="right", size="small")
    c.label((m - a - 0.05, y0), "0", pos="left", size="small")
    c.label((m + a + 0.1, y0), "E", pos="right", size="small")
    c.label((top[0] - 0.15, top[1] + 0.1), r"h^0(\mathcal{O}_E(P - O))", pos="above", size="small", color="series1")
