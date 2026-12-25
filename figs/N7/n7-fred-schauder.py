"""N7, Chapter 9, fig:fred-schauder. A map of a disc with a fixed point, and the approximation in Schauder's proof.

Left: f(p) = 0.8 R p + b on the closed unit disc, with R the rotation by 30 degrees and b = (0.12, 0.05). Then
|f(p)| <= 0.8 + |b| < 1, so f maps the disc into itself, and its fixed point is (I - 0.8 R)^{-1} b. Arrows go from
points p of the disc to f(p). Right: a compact convex set C (a filled ellipse), an epsilon-net x_i of it from a triangular grid,
a point x, the circle of radius epsilon around x, and P_eps(x) = sum mu_i(x) x_i / sum mu_i(x) with the weights
mu_i(x) = max(0, eps - |x - x_i|). The program checks that the x_i form an epsilon-net of C, that P_eps(x) lies in the
convex hull of the x_i near x, and that |P_eps(x) - x| < eps.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure

TH = math.radians(30)
R = np.array([[math.cos(TH), -math.sin(TH)], [math.sin(TH), math.cos(TH)]])
B = np.array([0.12, 0.05])


def f(p):
    return 0.8 * R @ np.asarray(p, float) + B


FIX = np.linalg.solve(np.eye(2) - 0.8 * R, B)
assert np.allclose(f(FIX), FIX) and np.linalg.norm(FIX) < 1
assert 0.8 + np.linalg.norm(B) < 1
STARTS = [np.array([r * math.cos(a), r * math.sin(a)]) for r in (0.5, 0.92)
          for a in np.radians(np.arange(0, 360, 60 if r < 0.6 else 36))]

AX, AY, C0 = 1.5, 0.9, np.array([0.0, 0.0])            # the ellipse C
EPS = 0.7
ROW = 0.5 * math.sqrt(3) / 2
GRID = [np.array([0.5 * i + 0.25 * (j % 2), ROW * j]) for i in range(-4, 5) for j in range(-3, 4)]
NET = [g for g in GRID if (g[0] / AX) ** 2 + (g[1] / AY) ** 2 <= 1]
T = np.linspace(0, 2 * math.pi, 200)
for t in T:
    for s in (0.25, 0.5, 0.75, 1.0):
        y = np.array([s * AX * math.cos(t), s * AY * math.sin(t)])
        assert min(np.linalg.norm(y - g) for g in NET) < EPS
X = np.array([0.68, 0.55])
MU = [max(0.0, EPS - np.linalg.norm(X - g)) for g in NET]
NEAR = [g for g, m in zip(NET, MU) if m > 0]
P = sum(m * g for m, g in zip(MU, NET)) / sum(MU)
assert 0.15 < np.linalg.norm(P - X) < EPS and len(NEAR) == 5
LABELLED = min(NET, key=lambda g: np.linalg.norm(g - np.array([-1.0, 0.0])))


def cross(u, v):
    return u[0] * v[1] - u[1] * v[0]


def hull(pts):
    pts = sorted(map(tuple, pts))

    def half(seq):
        h = []
        for p in seq:
            while len(h) >= 2 and cross(np.subtract(h[-1], h[-2]), np.subtract(p, h[-2])) <= 0:
                h.pop()
            h.append(p)
        return h

    lo, up = half(pts), half(pts[::-1])
    return lo[:-1] + up[:-1]


HULL = hull(NEAR)
for i in range(len(HULL)):                                # P is on the inner side of each edge
    a, b = np.array(HULL[i]), np.array(HULL[(i + 1) % len(HULL)])
    assert cross(b - a, P - a) >= -1e-12

ALT = ("Two panels. Left: a closed disc with short arrows from points on two circles inside it to their images under "
       "a map f that turns and shrinks the disc, and the arrows turn around a marked fixed point near the centre. "
       "Right: a shaded ellipse, the set C, with a grid of dots in it, the points x_i of an epsilon-net. A point x "
       "has a dashed circle of radius epsilon around it; the five net points inside the circle span a shaded "
       "polygon, their convex hull, and the point P_eps(x), close to x, lies in that polygon.")


@figure("n7-fred-schauder", size=(FULL, 2.2), panels=2, share=False, aspect="equal", alt=ALT)
def schauder(left, right):
    left.region([(math.cos(t), math.sin(t)) for t in T], color="accent", k=0.9)
    left.circle((0, 0), 1.0, color="ink", width=0.8)
    for p in STARTS:
        q = f(p)
        left.arrow(p, q, color="muted", width=0.5)
        left.point(p, r=0.9, color="muted")
    left.point(FIX, r=1.8, color="accent")
    left.label(FIX, "f(x) = x", pos="below right", size="scriptsize", color="accent", gap=3, halo=True)
    left.caption = "a map of the disc into itself"
    right.region([(AX * math.cos(t), AY * math.sin(t)) for t in T], color="accent", k=0.92, edge="ink", width=0.6)
    right.region(HULL, color="accent", k=0.6, edge="accent", width=0.6)
    for g in NET:
        right.point(g, r=1.0, color="muted")
    right.circle(X, EPS, color="muted", width=0.5, dash="dashed")
    right.point(X, r=1.4)
    right.label(X, "x", pos="above left", size="scriptsize", gap=2)
    right.point(P, r=1.4, color="accent")
    right.label(P, r"P_\varepsilon(x)", pos="below right", size="scriptsize", color="accent", gap=2)
    right.label(LABELLED, "x_i", pos="above", size="scriptsize", color="muted", gap=2)
    right.label((AX, 0), "C", pos="right", size="scriptsize", gap=3)
    right.caption = r"an $\varepsilon$-net and $P_\varepsilon(x)$"
