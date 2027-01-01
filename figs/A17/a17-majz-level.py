"""A17, Chapter 3, fig:majz-level. Level lines of the entropy on the probability vectors of length 3.

A vector p = (p_1, p_2, p_3) with p_i >= 0 and total 1 is the point p_1 A + p_2 B + p_3 C of an equilateral triangle.
H(p) = -sum p_i log p_i. The level lines are drawn at H = 0.8, 0.95, H_0 and 1.08, where H_0 = H(1/2, 1/3, 1/6);
each is found along 240 rays from the center, on which H decreases, by bisection. The shaded hexagon is the hull of
the six permutations of (1/2, 1/3, 1/6), the set of p majorized by it. The method: the program checks that H is
largest at the center with the value log 3, that the six corners have H = H_0, and that H >= H_0 at 400 random
points of the hexagon.
"""

import itertools

import numpy as np

from mhb.figlib import FULL, figure

A, B, C = np.array([0.0, 0.0]), np.array([1.0, 0.0]), np.array([0.5, np.sqrt(3) / 2])
TRI = np.array([A, B, C])
CEN = TRI.mean(axis=0)


def H(p):
    p = np.asarray(p, float)
    q = p[p > 0]
    return float(-(q * np.log(q)).sum())


def bary(z):
    """The probability vector of the point z of the triangle."""
    M = np.array([[A[0], B[0], C[0]], [A[1], B[1], C[1]], [1, 1, 1]])
    return np.linalg.solve(M, [z[0], z[1], 1.0])


P0 = (1 / 2, 1 / 3, 1 / 6)
H0 = H(P0)
assert abs(H0 - 1.0114) < 1e-4 and abs(H((1 / 3,) * 3) - np.log(3)) < 1e-12
CORNERS = sorted(set(itertools.permutations(P0)))
HEXP = [np.asarray(p) @ TRI for p in CORNERS]
HEXP.sort(key=lambda z: np.arctan2(z[1] - CEN[1], z[0] - CEN[0]))
assert all(abs(H(p) - H0) < 1e-12 for p in CORNERS)
rng = np.random.default_rng(3)
for _ in range(400):
    w = rng.dirichlet(np.ones(6))
    assert H(w @ np.array(CORNERS)) >= H0 - 1e-12


def edge_t(d):
    """The largest t with CEN + t d in the triangle."""
    t = np.inf
    for z in bary(CEN + d) - bary(CEN):
        if z < 0:
            t = min(t, (1 / 3) / -z)
    return t


def level(c, n=240):
    pts = []
    for a in np.linspace(0, 2 * np.pi, n, endpoint=False):
        d = np.array([np.cos(a), np.sin(a)])
        lo, hi = 0.0, edge_t(d)
        assert H(bary(CEN + hi * d)) < c
        for _ in range(50):
            mid = (lo + hi) / 2
            lo, hi = (mid, hi) if H(bary(CEN + mid * d)) > c else (lo, mid)
        pts.append(CEN + lo * d)
    return pts


LEVELS = [0.8, 0.95, H0, 1.08]

ALT = ("An equilateral triangle with the corners labeled (1, 0, 0), (0, 1, 0) and (0, 0, 1). Four closed level "
       "curves of the entropy circle the center (1/3, 1/3, 1/3), which is marked by a dot. The curves are round near the "
       "center and become more like the triangle further out. A shaded hexagon with corners at the six permutations "
       "of (1/2, 1/3, 1/6) sits inside the third curve from the outside. This curve is in color and passes through the six corners.")


@figure("a17-majz-level", size=(FULL, 2.6), alt=ALT)
def entropy_levels(cv):
    cv.region(HEXP, color="accent", k=0.8, edge="accent")
    cv.polygon(list(TRI), color="ink")
    for c in LEVELS:
        cv.polygon(level(c), color="accent" if c == H0 else "muted")
    cv.point(CEN, r=1.5)
    cv.label(A, "(1, 0, 0)", pos="below left", size="footnotesize")
    cv.label(B, "(0, 1, 0)", pos="below right", size="footnotesize")
    cv.label(C, "(0, 0, 1)", pos="above", size="footnotesize")
