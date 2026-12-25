"""N10, Chapter 2, fig:hgr-opening. The Henon map near its fixed point p+ and its linear part.

H(x, y) = (1 - 1.4 x^2 + y, 0.3 x) has the fixed points with x = (-0.7 +- sqrt(0.49 + 5.6)) / 2.8; p+ = (0.6314,
0.1894) is the one with the plus sign. DH(p+) has the rows (-2.8 x, 1) and (0.3, 0), with the eigenvalues -1.9237
and 0.1559. The stable curve of p+ is traced by the inverse H^{-1}(u, v) = (v / 0.3, u - 1 + 1.4 (v / 0.3)^2) from
a short segment of the stable line, and the unstable curve by H from a short segment of the unstable line. Both
panels are drawn in coordinates relative to p+. The program checks the fixed point, the eigenvalues, the inverse,
and that every orbit drawn changes side of the stable line at each step once it is near the unstable line.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure, style

A, B = 1.4, 0.3
X = (-(1 - B) + math.sqrt((1 - B) ** 2 + 4 * A)) / (2 * A)
P = np.array([X, B * X])


def H(z):
    return np.array([1 - A * z[0] ** 2 + z[1], B * z[0]])


def Hinv(z):
    x = z[1] / B
    return np.array([x, z[0] - 1 + A * x * x])


assert np.allclose(H(P), P, atol=1e-15) and abs(P[0] - 0.6314) < 5e-5 and abs(P[1] - 0.1894) < 5e-5
D = np.array([[-2 * A * X, 1.0], [B, 0.0]])
EV, VEC = np.linalg.eig(D)
iu, is_ = (0, 1) if abs(EV[0]) > 1 else (1, 0)
MU, MS = EV[iu].real, EV[is_].real
assert round(MU, 4) == -1.9237 and round(MS, 4) == 0.1559
VU, VS = VEC[:, iu].real, VEC[:, is_].real
for z in [np.array([0.3, -0.2]), np.array([-1.0, 0.4])]:
    assert np.allclose(Hinv(H(z)), z, atol=1e-14) and np.allclose(H(Hinv(z)), z, atol=1e-14)

W = 0.32


def inside(d):
    return abs(d[0]) <= W and abs(d[1]) <= W


def manifold(step, v, lam, n):
    """The curve through p+ tangent to v: points p+ + s v with 1e-4 <= |s| < 1e-4 |lam| on both sides, pushed out n
    times by step, sorted along v."""
    seg = [P + sign * 1e-4 * abs(lam) ** (k / 60) * v for sign in (1, -1) for k in range(60)]
    pts, cur = list(seg), seg
    for _ in range(n):
        cur = [step(z) for z in cur]
        pts += cur
    pts.sort(key=lambda z: float(np.dot(z - P, v)))
    return [tuple(z - P) for z in pts if inside(z - P)]


UNST = manifold(H, VU, MU, 12)
STAB = manifold(Hinv, VS, 1 / MS, 6)

# four starting points near the stable line, at distance 0.28 along it, with small offsets along the unstable line
STARTS = [sgn * 0.28 * VS / np.linalg.norm(VS) + e * VU for sgn in (1, -1) for e in (0.006, -0.015)]


def orbit(step, z0):
    out, z = [z0], z0
    for _ in range(30):
        z = step(z)
        if not inside(z):
            break
        out.append(z)
    return out


NL = [[tuple(d) for d in orbit(lambda d: H(P + d) - P, np.array(s))] for s in STARTS]
LIN = [[tuple(d) for d in orbit(lambda d: D @ d, np.array(s))] for s in STARTS]


def side(d):
    """The sign of the component of d along the unstable eigenvector."""
    c = np.linalg.solve(np.column_stack([VU, VS]), np.array(d))
    return c[0]


for O in LIN:
    assert len(O) >= 4
    assert all(side(p) * side(q) < 0 for p, q in zip(O, O[1:]))
for O in NL:
    assert len(O) >= 4
    assert all(side(p) * side(q) < 0 for p, q in zip(O, O[1:]) if math.hypot(*p) < 0.2 and math.hypot(*q) < 0.2)

ALT = ("Two square panels centred on the fixed point. Left: two accent curves cross at the centre, a steep one that "
       "bends a little, the stable curve, and a shallow one that is almost straight, the unstable curve; four orbits "
       "of dots come in along the steep curve and leave along the shallow one, hopping from one side to the other at "
       "each step. Right: the same picture for the linear map, with two straight accent lines in place of the curves.")


@figure("n10-hgr-opening", size=(FULL, 2.7), panels=2, share=False, alt=ALT)
def opening(a, b):
    for c, orbits in ((a, NL), (b, LIN)):
        c.view(-W, W, -W, W)
        c.segment((-W, 0), (W, 0), color="muted", width=style.AXIS)
        c.segment((0, -W), (0, W), color="muted", width=style.AXIS)
        for O in orbits:
            for p, q in zip(O, O[1:]):
                if math.dist(p, q) > 0.04:
                    c.arrow(p, q, color="muted", width=style.AXIS)
            for p in O:
                c.point(p, r=1.2)
        c.point((0, 0), r=1.6, color="accent")
    a.path(UNST, color="accent", width=style.CURVE)
    a.path(STAB, color="accent", width=style.CURVE)
    for v in (VU, VS):
        t = W / max(abs(v[0]), abs(v[1]))
        b.segment(tuple(-t * v), tuple(t * v), color="accent", width=style.CURVE)
    a.caption = r"$H$ near $p_+$"
    b.caption = r"$DH(p_+)$"
