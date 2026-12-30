"""D13, Chapter 13, fig:zsl-seven. Left: three lines in general position cut the plane into 7 regions, and one of
them (shaded) is bounded. Right: three lines through one point cut the plane into 6 regions, and none is bounded.
Checked below: the lines are computed from their normals, a fine grid of sign vectors inside the drawn disc finds
exactly 7 and 6 regions, the shaded triangle is the region with all signs negative, and each number sits in its
own region at a distance from every line and from the rim that is more than the size of the label."""

import math
from itertools import combinations

import numpy as np

from mhb.figlib import figure
from mhb.figlib.tikz import text_size

R = 2.2
ANG = [90.0, 210.0, 330.0]
NRM = [np.array([math.cos(math.radians(a)), math.sin(math.radians(a))]) for a in ANG]
GAP = 0.9
W_IN = 5.0
SCALE = (W_IN - 0.12) * 2.54 / (4 * R + GAP)     # cm per unit, both panels at one scale


def chord(nrm, c):
    y0 = c * nrm
    d = np.array([-nrm[1], nrm[0]])
    h = math.sqrt(R * R - c * c)
    return y0 - h * d, y0 + h * d


def grid(step=0.01):
    g = np.arange(-R, R, step) + 0.0037
    X, Y = np.meshgrid(g, g + 0.0021)
    inside = X * X + Y * Y < R * R
    return X[inside], Y[inside]


def regions(c):
    X, Y = grid()
    code = np.zeros(X.shape, dtype=np.int64)
    dist = np.full(X.shape, np.inf)
    for k, nrm in enumerate(NRM):
        f = nrm[0] * X + nrm[1] * Y - c
        code |= (f > 0).astype(np.int64) << k
        dist = np.minimum(dist, np.abs(f))
    dist = np.minimum(dist, R - np.hypot(X, Y))
    out = {}
    for cd in np.unique(code):
        m = code == cd
        i = np.argmax(np.where(m, dist, -1.0))
        out[int(cd)] = (np.array([X[i], Y[i]]), float(dist[i]))
    return out


LEFT = regions(0.6)
RIGHT = regions(0.0)
assert len(LEFT) == 7 and len(RIGHT) == 6
assert 0 in LEFT and 0 not in RIGHT          # all signs negative: the triangle, only on the left
HALF = 0.5 * max(text_size("7")) / SCALE
for reg in (LEFT, RIGHT):
    for p, d in reg.values():
        assert d > HALF + 0.08, d

TRI = [np.linalg.solve(np.array([NRM[i], NRM[j]]), [0.6, 0.6]) for i, j in combinations(range(3), 2)]
for v in TRI:
    assert abs(np.linalg.norm(v) - 1.2) < 1e-9


def order(reg):
    """Number the regions counterclockwise from the bounded one (if any), then by angle."""
    keys = sorted(reg, key=lambda k: (k != 0, math.atan2(reg[k][0][1], reg[k][0][0]) % (2 * math.pi)))
    return [reg[k][0] for k in keys]


ALT = ("Two discs. In the left disc three lines meet in pairs and make a small shaded triangle in the middle; the "
       "seven regions carry the numbers 1 to 7, and number 1 is the triangle. In the right disc three lines pass "
       "through the center; the six regions carry the numbers 1 to 6. Under the discs: R = 7, B = 1 and R = 6, B = 0.")


@figure("d13-zsl-seven", size=(W_IN, 2.5), aspect="equal", alt=ALT)
def seven(c):
    c.region([tuple(v) for v in TRI])
    for k, (c0, reg, words) in enumerate([(0.6, LEFT, "R = 7,\\ B = 1"), (0.0, RIGHT, "R = 6,\\ B = 0")]):
        ox = k * (2 * R + GAP)
        for nrm in NRM:
            p, q = chord(nrm, c0)
            c.segment((ox + p[0], p[1]), (ox + q[0], q[1]), width=1.0)
        for i, p in enumerate(order(reg)):
            c.label((ox + p[0], p[1]), str(i + 1), pos="center")
        c.label((ox, -R - 0.3), words, pos="center")
