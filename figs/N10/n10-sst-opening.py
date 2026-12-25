"""N10, Chapter 4, fig:sst-opening. A saddle connection and the two ways a perturbation breaks it.

The system x' = 1 - x^2, y' = x y + eps has the saddles (-1, eps) and (1, -eps). On -1 < x < 1 the solutions are
x = tanh t, y = cosh t (C + eps gd(t)) with gd(t) = 2 arctan(e^t), so the unstable branch of the left saddle is
y = eps cosh t gd(t) and the stable branch of the right saddle is y = -eps cosh t (pi - gd(t)) (prop:sst-saddle-
connection). The program checks both formulas against the equation and against RK4, checks that at x = 0 the gap
between them is pi eps, and computes the outer branches and a few grey orbits by RK4. For eps = 0 the segment
-1 < x < 1 of the x-axis is a saddle connection.
"""

import math

from mhb.figlib import FULL, figure, style
from n10tick import halo_ticks

X0, X1, Y0, Y1 = -1.75, 1.75, -1.25, 1.25
EPS = (-0.15, 0.0, 0.15)


def field(p, eps):
    x, y = p
    return (1 - x * x, x * y + eps)


def rk4(p, eps, h, n):
    out = [p]
    for _ in range(n):
        x, y = p
        k1 = field(p, eps)
        k2 = field((x + h / 2 * k1[0], y + h / 2 * k1[1]), eps)
        k3 = field((x + h / 2 * k2[0], y + h / 2 * k2[1]), eps)
        k4 = field((x + h * k3[0], y + h * k3[1]), eps)
        p = (x + h / 6 * (k1[0] + 2 * k2[0] + 2 * k3[0] + k4[0]), y + h / 6 * (k1[1] + 2 * k2[1] + 2 * k3[1] + k4[1]))
        if not (X0 - 0.3 <= p[0] <= X1 + 0.3 and Y0 - 0.3 <= p[1] <= Y1 + 0.3):
            break
        out.append(p)
    return out


def gd(t):
    return 2 * math.atan(math.exp(t))


def wu(t, eps):
    return (math.tanh(t), eps * math.cosh(t) * gd(t))


def ws(t, eps):
    return (math.tanh(t), -eps * math.cosh(t) * (math.pi - gd(t)))


# the formulas solve the equation: d/dt of the curve equals the field, by central differences
for eps in EPS:
    for t in [k / 10 for k in range(-40, 41)]:
        for c in (wu, ws):
            a, b = c(t - 1e-5, eps), c(t + 1e-5, eps)
            d = ((b[0] - a[0]) / 2e-5, (b[1] - a[1]) / 2e-5)
            v = field(c(t, eps), eps)
            assert abs(d[0] - v[0]) < 1e-6 and abs(d[1] - v[1]) < 1e-6
    # the limits: the unstable branch starts at the left saddle, the stable branch ends at the right one
    assert abs(wu(-15, eps)[1] - eps) < 1e-6 and abs(ws(15, eps)[1] + eps) < 1e-6
    # the gap at x = 0 is pi eps
    assert abs(wu(0, eps)[1] - ws(0, eps)[1] - math.pi * eps) < 1e-12
    # RK4 from a point of the formula stays on it
    q = rk4(wu(-3, eps), eps, 0.001, 3000)
    assert abs(q[-1][1] - wu(0, eps)[1]) < 1e-6


def branch(eps, t0, t1, c):
    pts = []
    for k in range(201):
        p = c(t0 + (t1 - t0) * k / 200, eps)
        if Y0 - 0.2 <= p[1] <= Y1 + 0.2:
            pts.append(p)
    return pts


def outer(eps, side):
    """The outer branch: unstable from (-1, eps) to the left (side = -1), stable into (1, -eps) from the right."""
    if side < 0:
        s = (-1 - 1e-6, eps)
        return rk4(s, eps, 0.002, 4000)[::5]
    # the symmetry (x, y, t) -> (-x, -y, -t) keeps the system and swaps the saddles, so it takes the left branch
    # of the unstable manifold of (-1, eps) to the right branch of the stable manifold of (1, -eps)
    return [(-x, -y) for x, y in rk4((-1 - 1e-6, eps), eps, 0.002, 4000)][::5]


# the right outer branch ends at the right saddle: forward RK4 from a point on it comes close to (1, -eps)
for eps in EPS:
    r = outer(eps, 1)
    assert abs(r[0][0] - 1) < 1e-5 and abs(r[0][1] + eps) < 1e-5
    q = rk4(r[len(r) // 4], eps, 0.002, 3000)
    assert min(math.hypot(x - 1, y + eps) for x, y in q) < 0.02


GREY = [(-1.6, 1.0), (-1.6, -1.0), (1.6, 1.0), (1.6, -1.0), (-0.6, 1.2), (0.6, -1.2), (-0.6, -1.2), (0.6, 1.2),
        (0, 0.5), (0, -0.5)]


def grey(eps):
    out = []
    for p in GREY:
        f = rk4(p, eps, 0.005, 2000)
        b = rk4(p, eps, -0.005, 2000)
        out.append((list(reversed(b)) + f[1:])[::4])
    return out


ALT = ("Three phase portraits side by side, for epsilon negative, zero and positive. Each has a saddle near "
       "(-1, 0) and a saddle near (1, 0), with vertical separatrices through them. In the middle panel the "
       "horizontal segment between the saddles is one orbit that joins them. In the outer panels the curve leaving "
       "the left saddle and the curve entering the right saddle pass each other, one below the other on the left "
       "and the other way round on the right.")


@figure("n10-sst-opening", size=(FULL, 2.0), panels=3, share=False, alt=ALT)
def opening(a, b, c):
    for cv, eps in zip((a, b, c), EPS):
        cv.view(X0, X1, Y0, Y1)
        cv.axes(X0, X1 - 0.12, Y0, Y1 - 0.42, xticks=(), yticks=(), zero="", over=0.1)
        for g in grey(eps):
            cv.path(g, color="muted", width=style.CONSTR)
        # the vertical separatrices x = -1 (stable of the left saddle) and x = 1 (unstable of the right saddle)
        cv.segment((-1, Y0), (-1, Y1), color="ink", width=style.VECTOR)
        cv.segment((1, Y0), (1, Y1), color="ink", width=style.VECTOR)
        cv.path(outer(eps, -1), color="accent", width=style.CURVE)
        cv.path(outer(eps, 1), color="ink", width=style.CURVE, dash="dashed")
        cv.path(branch(eps, -8, 8, wu), color="accent", width=style.CURVE)
        cv.path(branch(eps, -8, 8, ws), color="ink", width=style.CURVE, dash="dashed")
        cv.point((-1, eps), r=1.6)
        cv.point((1, -eps), r=1.6)
    halo_ticks(a, b, c, every=True)
    a.caption = r"$\varepsilon = -0.15$"
    b.caption = r"$\varepsilon = 0$"
    c.caption = r"$\varepsilon = 0.15$"
