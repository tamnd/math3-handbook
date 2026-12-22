"""C8, Chapter 11, fig:kam-islands. The main island of the kicked rotor and the pendulum of prop:kam-resonance-pendulum.

(a) Orbits for K = 0.3 and the separatrices p = 2 pi m +- 2 sqrt(K) sin(q/2). (b) The width of the island on q = pi,
from orbits: the starts (pi, p) with |p| < 4 sqrt K whose orbit of 4000 kicks stays in 0 < q < 2 pi. The program asserts
the widths of the table (1.25, 2.13, 2.69 at K = 0.1, 0.3, 0.5) to 0.02, and a width near 3 at K = 0.7.
"""

import math

import numpy as np
from kamkit import TWO_PI, orbits

from mhb.figlib import FULL, figure, style

PI = math.pi


def width(K, n=4000, step=0.0025):
    p0 = np.arange(0, 2.4 * math.sqrt(K), step)
    q, p = np.full(len(p0), PI), p0.copy()
    ok = np.ones(len(p0), bool)
    for _ in range(n):
        p = p + K * np.sin(q)
        q = q + p
        ok &= (q > 0) & (q < TWO_PI)
        q = np.where(ok, q, PI)
        p = np.where(ok, p, 0)
    return 2 * p0[np.argmin(ok)]


W = [(K, width(K)) for K in np.arange(1, 8) / 10]
for K, w in ((0.1, 1.25), (0.3, 2.13), (0.5, 2.69)):
    assert abs(W[round(10 * K) - 1][1] - w) < 0.02, (K, W)

assert 3.0 < W[6][1] < 3.1
KA = 0.3
Q, P = orbits(KA, np.full(9, PI), [0.35, 0.7, 1.0, 1.25, 1.6, 2.0, 2.45, 2.8, PI], 400)

ALT = ("Two panels. Left: the plane of q and p with p from -pi/2 to 5 pi/2. Dots of orbits form loops around (pi, 0) and "
       "(pi, 2 pi) and wavy lines between them. Accent curves outline two eyes. Right: the width over K. An accent "
       "curve like a square root rises to a dashed horizontal line at 2 pi, and points lie on it for small K and a "
       "little below it later.")


@figure("c8-kam-islands", size=(FULL, 2.9), panels=2, aspect="auto", alt=ALT)
def islands(a, b):
    a.axes(0, TWO_PI, -PI / 2, 2.5 * PI, xlabel="q", ylabel="p", xticks=(PI, TWO_PI), xticklabels=(r"\pi", r"2\pi"),
           yticks=(0, PI, TWO_PI), yticklabels=("0", r"\pi", r"2\pi"), origin=(0, -PI / 2), zero="0")
    for j in range(Q.shape[1]):
        q, p = Q[:, j], P[:, j]
        pts = [(x, y) for x, y in zip(q, p)] + [(x, y + TWO_PI) for x, y in zip(q, p)]
        pts += [(TWO_PI - x, TWO_PI - y) for x, y in zip(q, p)] + [(TWO_PI - x, -y) for x, y in zip(q, p)]
        seen = {}
        for x, y in pts:
            if -PI / 2 < y < 2.5 * PI:
                seen[(int(x * 9), int(y * 14))] = (x, y)
        a.points(list(seen.values()), color="muted", r=0.35)
    s = np.linspace(0, TWO_PI, 121)
    for m in (0, 1):
        for sg in (1, -1):
            a.path([(x, TWO_PI * m + sg * 2 * math.sqrt(KA) * math.sin(x / 2)) for x in s], color="accent", width=style.CURVE)
    b.axes(0, 2.8, 0, 7, xlabel="K", ylabel="", xticks=(0.5, 1, 2), yticks=(2, 4, TWO_PI), yticklabels=("2", "4", r"2\pi"), zero="0")
    b.segment((0, TWO_PI), (2.75, TWO_PI), color="muted", width=style.CTRL, dash="dashed")
    top = PI * PI / 4
    b.path([(u * u, 4 * u) for u in np.linspace(0, math.sqrt(top), 80)], color="accent", width=style.CURVE)
    b.label((1.45, 4 * math.sqrt(1.45)), r"4\sqrt{K}", pos="below right", color="accent")
    b.points(W, color="ink", r=1.8)
