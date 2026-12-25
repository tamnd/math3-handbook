"""N4, Chapter 5, fig:lvar-mathieu-chart. The stability chart of the Mathieu equation y'' + (a - 2q cos 2t) y = 0.

The trace D(a, q) of the monodromy matrix on a grid of 441 x 161 points of [-1, 10] x [0, 4], by rk4 on the four
entries with 400 steps over [0, pi], vectorized over the grid (the same computation as alg:lvar-mathieu-chart). The
unstable set |D| > 2 is drawn row by row: in each row the ends of the unstable intervals are found by linear
interpolation of |D| - 2, and the intervals of consecutive rows are joined into the tongues. The program checks
D = 2 cos(pi sqrt a) on the row q = 0 to 1e-7, the traces -2.0247 at (1, 0.1), 1.762 at (-0.1, 0.5) and 2.232 at
(-0.1, 0.4), the six points of the Go test TestChart, and that the unstable intervals form four tongues, from
a = 0, 1, 4 and 9. The tongue from a = 0 lies left of a curve that leaves the window through the left edge near
q = 1.55. The tongue from a = 9 is thinner than the grid for q < 0.6; its intervals are joined across the gap.
"""

import math

import numpy as np

from mhb.figlib import WIDE, figure, style

NA, NQ, NS = 441, 161, 400
AS = np.linspace(-1.0, 10.0, NA)
QS = np.linspace(0.0, 4.0, NQ)


def trace(a, q, n=NS):
    a, q = np.broadcast_arrays(np.asarray(a, float), np.asarray(q, float))
    h = math.pi / n
    y1, v1 = np.ones_like(a), np.zeros_like(a)
    y2, v2 = np.zeros_like(a), np.ones_like(a)

    def rhs(t, y, v):
        return v, -(a - 2 * q * math.cos(2 * t)) * y

    for k in range(n):
        t = k * h
        out = []
        for y, v in ((y1, v1), (y2, v2)):
            k1 = rhs(t, y, v)
            k2 = rhs(t + h / 2, y + h / 2 * k1[0], v + h / 2 * k1[1])
            k3 = rhs(t + h / 2, y + h / 2 * k2[0], v + h / 2 * k2[1])
            k4 = rhs(t + h, y + h * k3[0], v + h * k3[1])
            out.append((y + h / 6 * (k1[0] + 2 * k2[0] + 2 * k3[0] + k4[0]),
                        v + h / 6 * (k1[1] + 2 * k2[1] + 2 * k3[1] + k4[1])))
        (y1, v1), (y2, v2) = out
    return y1 + v2


AA, QQ = np.meshgrid(AS, QS)
D = trace(AA, QQ)
pos = AS > 0
assert np.max(np.abs(D[0, pos] - 2 * np.cos(math.pi * np.sqrt(AS[pos])))) < 1e-7
pts = trace(np.array([1.0, -0.1, -0.1]), np.array([0.1, 0.5, 0.4]), 2000)
assert np.max(np.abs(pts - [-2.0247, 1.762, 2.232])) < 1e-3, pts
for a, q, stable in ((1, 0.1, False), (0.5, 0.1, True), (2, 0.5, True), (4, 0.5, False), (1, 1, False),
                     (0.1, 0.5, True)):
    assert (abs(float(trace(a, q, 2000))) < 2) == stable, (a, q)
G = np.abs(D) - 2


def runs(j):
    g = G[j]
    out, lo = [], None
    for i in range(NA):
        if g[i] > 0 and lo is None:
            lo = AS[0] if i == 0 else AS[i - 1] + (AS[i] - AS[i - 1]) * (-g[i - 1]) / (g[i] - g[i - 1])
        if lo is not None and (i == NA - 1 or g[i + 1] <= 0):
            hi = AS[-1] if i == NA - 1 else AS[i] + (AS[i + 1] - AS[i]) * g[i] / (g[i] - g[i + 1])
            out.append((float(lo), float(hi)))
            lo = None
    return out


TONGUES = []
for j in range(1, NQ):
    used = set()
    for lo, hi in runs(j):
        mid = 0.5 * (lo + hi)
        near = [k for k, tg in enumerate(TONGUES) if k not in used and tg[-1][0] == QS[j - 1]
                and lo < tg[-1][2] and hi > tg[-1][1]]
        near = near or [k for k, tg in enumerate(TONGUES) if k not in used and QS[j] - tg[-1][0] < 0.3
                        and abs(mid - 0.5 * (tg[-1][1] + tg[-1][2])) < 0.3]
        if near:
            TONGUES[near[0]].append((float(QS[j]), lo, hi))
            used.add(near[0])
        else:
            TONGUES.append([(float(QS[j]), lo, hi)])
            used.add(len(TONGUES) - 1)
BASES = []
for tg in TONGUES:
    q0, lo0, hi0 = tg[0]
    k = round(math.sqrt(max(0.5 * (lo0 + hi0), 0.0)))
    BASES.append(k * k)
assert BASES == [0, 1, 4, 9] and len(TONGUES) == 4, [(tg[0], tg[-1]) for tg in TONGUES]
assert TONGUES[0][-1][0] < 1.6 and all(tg[-1][0] == QS[-1] for tg in TONGUES[1:])
assert TONGUES[3][0][0] < 0.7
POLYS = []
for tg, k2 in zip(TONGUES, BASES):
    base = [(AS[0], 0.0), (0.0, 0.0)] if k2 == 0 else [(float(k2), 0.0)]
    POLYS.append(base + [(hi, q) for q, lo, hi in tg] + [(lo, q) for q, lo, hi in tg][::-1])
DOTS = [(1.0, 0.1), (-0.1, 0.5), (-0.1, 0.4)]

ALT = ("The plane with a from minus 1 to 10 across and q from 0 to 4 up. Shaded tongues of instability rise from the "
       "points a = 1, 4 and 9 of the bottom axis and widen upward. Another shaded region, left of a = 0, fills the "
       "lower left corner. Between them white regions of stability narrow as q grows. Three dots sit near the "
       "bottom: one in the tongue at a = 1, and two at a = minus 0.1, one in the white region and one just inside "
       "the shaded part.")
H_IN = 2.6


@figure("n4-lvar-mathieu-chart", size=(WIDE, H_IN), aspect="auto", alt=ALT)
def chart(c):
    c.view(-1.6, 10.9, -0.45, 4.45)
    for P in POLYS:
        c.region(P, color="accent", edge="accent", width=style.CTRL)
    c.axes(-1, 10, 0, 4, xlabel="a", ylabel="q", xticks=[0, 1, 4, 9], yticks=[1, 2, 3, 4], zero="0",
           halo=["y4"])
    for p in DOTS:
        c.point(p, r=1.3)
