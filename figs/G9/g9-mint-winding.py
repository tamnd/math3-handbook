"""G9, Chapter 3, fig:mint-winding. A closed curve in the plane and the parity of each region.

The curve is e^{2it} + 0.6 e^{-it} with a small term 0.1 e^{it}. The program finds the crossings of the curve with itself,
walks round each region, and shades it if a ray from a point of it crosses the curve an odd number of times. It checks that the
regions on the two sides of each piece of the curve have different parities, and that the two drawn rays have 3 and 2
crossings.
"""

import cmath
import math

import numpy as np

from mhb.figlib import FULL, figure

N = 420
Z = [cmath.exp(2j * t) + 0.6 * cmath.exp(-1j * t) + 0.1 * cmath.exp(1j * t + 0.5j)
     for t in (2 * math.pi * (k + 0.37) / N for k in range(N))]
C = np.array([(z.real, z.imag) for z in Z])
D = np.roll(C, -1, axis=0) - C


def hits(p, v):
    """The parameters s > 0 with p + s v on the curve, in their order."""
    q = C - p
    det = v[0] * D[:, 1] - v[1] * D[:, 0]
    s = (q[:, 0] * D[:, 1] - q[:, 1] * D[:, 0]) / det
    t = (q[:, 0] * v[1] - q[:, 1] * v[0]) / det
    return sorted(s[(s > 0) & (t >= 0) & (t < 1)])


def parity(p):
    n = {len(hits(np.asarray(p, float), (math.cos(a), math.sin(a)))) % 2 for a in (0.313, 1.77, 3.51, 5.02)}
    assert len(n) == 1
    return n.pop()


CROSS = []                      # pairs of parameters in [0, N) with the same point
for i in range(N):
    for j in range(i + 2, N):
        if (j + 1) % N == i:
            continue
        det = D[i, 0] * D[j, 1] - D[i, 1] * D[j, 0]
        q = C[j] - C[i]
        s, t = (q[0] * D[j, 1] - q[1] * D[j, 0]) / det, (q[0] * D[i, 1] - q[1] * D[i, 0]) / det
        if 0 <= s < 1 and 0 <= t < 1:
            CROSS.append((i + s, j + t))
STOPS = sorted(x for pair in CROSS for x in pair)
PARTNER = {a: b for pair in CROSS for a, b in (pair, pair[::-1])}


def at(x):
    return C[int(x) % N] + (x % 1) * D[int(x) % N]


def piece(a, forward):
    """The part of the curve from the stop a to the next stop in the direction given, and that stop."""
    k = STOPS.index(a)
    b = STOPS[(k + (1 if forward else -1)) % len(STOPS)]
    lo, hi = (a, b) if forward else (b, a)
    hi += N if hi <= lo else 0
    pts = [at(lo)] + [C[m % N] for m in range(math.floor(lo) + 1, math.ceil(hi))] + [at(hi)]
    return (pts if forward else pts[::-1]), b


def region(a, forward):
    """The region on the left of the piece that starts at a: at each crossing turn as far left as possible."""
    first, out = (a, forward), []
    while True:
        pts, b = piece(a, forward)
        out += pts[:-1]
        back = pts[-2] - pts[-1]
        best = None
        for way in (True, False):
            o = PARTNER[b]
            q, _ = piece(o, way)
            d = q[1] - q[0]
            turn = (math.atan2(back[1], back[0]) - math.atan2(d[1], d[0])) % (2 * math.pi)
            if best is None or turn < best[0]:
                best = (turn, o, way)
        a, forward = best[1:]
        if (a, forward) == first:
            return np.array(out)


def side(a, forward):
    """The parity just to the left of the middle of a piece."""
    pts, _ = piece(a, forward)
    m = len(pts) // 2
    d = pts[m] - pts[m - 1]
    return parity((pts[m] + pts[m - 1]) / 2 + 1e-3 * np.array([-d[1], d[0]]) / np.linalg.norm(d))


REGIONS = []
for x in STOPS:
    assert {side(x, True), side(piece(x, True)[1], False)} == {0, 1}        # the two sides of one piece
    for way in (True, False):
        if side(x, way):
            r = region(x, way)
            if not any(len(r) == len(q) and np.allclose(sorted(map(tuple, r)), sorted(map(tuple, q))) for q in REGIONS):
                REGIONS.append(r)

Y, YV = np.array([-0.62, 0.95]), np.array([math.cos(-0.68), math.sin(-0.68)])
Q, QV = np.array([-1.35, -0.85]), np.array([math.cos(-0.06), math.sin(-0.06)])

ALT = ("A closed curve with three lobes round a middle region, which crosses itself three times. Some of the regions are shaded, so that two regions with a common "
       "side are never both shaded or both white. A ray from a point in a shaded region has three marked crossings with the "
       "curve, and a ray from a point in a white region has two.")


@figure("g9-mint-winding", size=(FULL * 0.7, 2.6), alt=ALT)
def winding(ax):
    assert len(CROSS) == 3 and len(REGIONS) == 3 and parity(Y) == 1 and parity(Q) == 0
    assert len(hits(Y, YV)) == 3 and len(hits(Q, QV)) == 2
    for r in REGIONS:
        ax.region(r, color="series1", k=0.80)
    ax.path(C, color="series1", width=1.5, closed=True)
    for p, v, name, where in ((Y, YV, r"\mathbf{y}", "left"), (Q, QV, r"\mathbf{z}", "left")):
        s = hits(p, v)
        ax.path([p, p + (s[-1] + 0.45) * v], color="series2", width=1.1, arrow="->")
        for x in s:
            ax.point(p + x * v, color="series2", r=1.8)
        ax.point(p, color="ink", r=2.0)
        ax.label(p, name, pos=where, gap=4)
