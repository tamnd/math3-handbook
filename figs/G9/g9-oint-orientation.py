"""G9, Chapter 4, fig:oint-orientation. The normal space first, and the end of a preimage at the boundary.

(a) Z is an arc of the plane N with its tangent vector z and a normal vector n such that (n, z) is positive. The curve X
crosses Z twice. The sign is that of det(x, z) for the tangent x of X. (b) X is a half disc, W is the preimage of a point
under a function, so k = 1. H is normal to W, w is the direction of W with (H, w) positive, and the outward normal n at the
end of W gives the sign of the boundary point. The signs of (H, n) and (n, H) are opposite.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure


def det(a, b):
    return float(a[0] * b[1] - a[1] * b[0])


def z_curve(y):
    return np.array([0.16 * y * y, y])


def x_curve(t):
    return np.array([1.15 - 2.1 * t * t, 0.82 * math.sin(1.35 * t) + 0.05])


def unit(v):
    v = np.array(v, float)
    return v / np.linalg.norm(v)


TS = np.linspace(-1, 1, 401)
GAP = [x_curve(t)[0] - 0.16 * x_curve(t)[1] ** 2 for t in TS]
HITS = [(TS[i] + TS[i + 1]) / 2 for i in range(400) if GAP[i] * GAP[i + 1] < 0]
assert len(HITS) == 2
SIGNS = []
for t in HITS:
    y = x_curve(t)[1]
    zt = unit((0.32 * y, 1))
    n = np.array([zt[1], -zt[0]])
    xt = unit(x_curve(t + 1e-5) - x_curve(t - 1e-5))
    assert det(n, zt) > 0 and np.sign(det(xt, zt)) == np.sign(xt @ n)
    SIGNS.append((x_curve(t), zt, n, xt, 1 if det(xt, zt) > 0 else -1))
assert [s[-1] for s in SIGNS] == [1, -1]

W0 = np.array([0.25, 0.0])


def w_curve(s):
    """W for 0 <= s <= 1. It ends at s = 1 on the boundary y = 0 of the half plane y >= 0."""
    return np.array([W0[0] - 0.55 * (1 - s) ** 2, 1.25 * (1 - s)])


OUT = np.array([0.0, -1.0])
END = unit(w_curve(1) - w_curve(1 - 1e-5))
H = np.array([1.0, 0.0])
assert np.allclose(END, OUT, atol=1e-4)
# (H, w) is positive for w = -n, so W is directed away from the boundary at this end, which gives the sign -1.
assert det(H, -OUT) > 0 and det(OUT, H) > 0 and det(H, OUT) < 0

ALT = ("Two panels. On the left, a curve Z that goes up and a curve X that crosses it twice, once from left to right with the "
       "sign plus and once from right to left with the sign minus. At the lower crossing a normal vector n and a tangent "
       "vector z of Z are drawn. On the right, a shaded half disc X with a curve W that starts on its straight boundary, with "
       "the outward vector n and the vector H along the boundary.")


@figure("g9-oint-orientation", size=(FULL * 0.9, 2.2), panels=2, share=False, alt=ALT)
def orientation(a, b):
    a.view(-1.3, 1.6, -1.25, 1.25)
    a.path([z_curve(y) for y in np.linspace(-1.15, 1.15, 81)], color="series2", width=1.4, arrow="->")
    a.path([x_curve(t) for t in np.linspace(-1, 1, 161)], color="series1", width=1.4, arrow="->")
    for p, zt, n, xt, s in SIGNS:
        if s > 0:
            a.arrow(p, p + 0.62 * n, color="ink", width=1.1)
            a.label(p + 0.62 * n, r"\mathbf{n}", pos="below right", gap=2)
            a.arrow(p, p + 0.5 * zt, color="ink", width=1.1)
            a.label(p + 0.5 * zt, r"\mathbf{z}", pos="left", gap=3)
        a.point(p, color="ink", r=2.0)
        a.label(p, "+1" if s > 0 else "-1", pos="below left" if s > 0 else "above left", gap=4)
    a.label(z_curve(-1.05), "Z", pos="right", color="series2", gap=5)
    a.label(x_curve(-0.95), "X", pos="below", color="series1", gap=5)

    b.view(-1.5, 1.6, -0.75, 1.6)
    ang = np.linspace(0, math.pi, 81)
    b.region([(1.3 * math.cos(t), 1.3 * math.sin(t)) for t in ang], color="series1", k=0.84)
    b.segment((-1.3, 0), (1.3, 0), color="series1", width=1.4)
    b.path([w_curve(s) for s in np.linspace(1, 0.17, 61)], color="series2", width=1.4, arrow="->")
    b.arrow(W0, W0 + 0.55 * OUT, color="ink", width=1.1)
    b.label(W0 + 0.55 * OUT, r"\mathbf{n}", pos="left", gap=3)
    b.arrow(W0, W0 + 0.55 * H, color="ink", width=1.1)
    b.label(W0 + 0.55 * H, "H", pos="above", gap=3)
    b.point(W0, color="ink", r=2.0)
    b.label(w_curve(0.4), "W", pos="right", color="series2", gap=5)
    b.label((-0.75, 0.3), "X", pos="center", color="series1")
    b.label((-1.3, 0), r"\partial X", pos="below right", color="series1", gap=4)
