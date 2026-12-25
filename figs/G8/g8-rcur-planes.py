"""G8, Chapter 4, fig:rcur-planes.

The sectional curvature K = cos^2 a cos^2 b + sin^2 a sin^2 b of the plane of cos a e1 + sin a f1 and cos b e2 + sin b f2 in
S^2 x S^2. (a) The level lines K = 0.1, ..., 0.9 for 0 <= a, b <= 90 degrees. Since cos 2a cos 2b = 2K - 1, they are graphs over
a, and the level 1/2 is the cross a = 45 or b = 45 degrees. (b) K along a = b, which is (1 + cos^2 2a)/2, and along
a + b = 90 degrees, which is (sin^2 2a)/2.

The program checks the formulas on a grid, the value 1/4 at a = 22.5 degrees of the second curve, and that random planes
of the product have K between 0 and 1.
"""

import math

import numpy as np

from g8rcurkit import Plot
from mhb.figlib import FULL, figure

H = math.pi / 2


def K(a, b):
    return (math.cos(a) * math.cos(b)) ** 2 + (math.sin(a) * math.sin(b)) ** 2


for a in np.linspace(0, H, 13):
    assert abs(K(a, a) - (1 + math.cos(2 * a) ** 2) / 2) < 1e-12
    assert abs(K(a, H - a) - math.sin(2 * a) ** 2 / 2) < 1e-12 and abs(K(math.pi / 4, a) - 0.5) < 1e-12
    for b in np.linspace(0, H, 13):
        assert abs(math.cos(2 * a) * math.cos(2 * b) - 2 * K(a, b) + 1) < 1e-12
assert abs(K(math.pi / 8, 3 * math.pi / 8) - 0.25) < 1e-12
rng = np.random.default_rng(4)
for _ in range(2000):
    q, _r = np.linalg.qr(rng.normal(size=(4, 2)))
    k = np.linalg.det(q[:2]) ** 2 + np.linalg.det(q[2:]) ** 2
    assert -1e-12 <= k <= 1 + 1e-12
ALT = ("Two panels. On the left level lines in a square of two angles from 0 to 90 degrees. They bend around the corners. "
       "The values are 1 at the lower left and upper right corners and 0 at the other two. On the right two curves that "
       "meet at the value 1/2 for 45 degrees. One starts and ends at 1, the other at 0.")


@figure("g8-rcur-planes", size=(FULL, 2.6), panels=2, ratios=(1.0, 1.25), share=False, alt=ALT)
def planes(a, b):
    deg = [(0, "0"), (H / 2, r"45^\circ"), (H, r"90^\circ")]
    p = Plot(a, (0, H), (0, H), xlabel=r"\alpha", ylabel=r"\beta", xticks=deg[1:], yticks=deg[1:], W=2.3, H=2.3)
    p.path([(H, 0), (H, H), (0, H)], color="muted", width=0.5)
    for k in (0.1, 0.2, 0.3, 0.4, 0.6, 0.7, 0.8, 0.9):
        m = 2 * k - 1
        t = math.acos(abs(m)) / 2
        for e in (1, -1):
            ss = [H / 2 - e * (H / 2 - t * math.sin(v)) for v in np.linspace(0, H, 40)]
            pts = [(s, math.acos(max(-1.0, min(1.0, m / math.cos(2 * s)))) / 2) for s in ss]
            p.path(pts, color="accent" if k > 0.5 else "muted", width=0.8)
    p.path([(H / 2, 0), (H / 2, H)], color="ink", width=0.9)
    p.path([(0, H / 2), (H, H / 2)], color="ink", width=0.9)
    for c, s in (((0.09, 0.09), "1"), ((H - 0.09, H - 0.09), "1"), ((H - 0.09, 0.09), "0"), ((0.09, H - 0.09), "0")):
        p.label(c, s, pos="center", gap=0)
    p.label((H / 2, H / 2), r"\frac{1}{2}", pos="above right", gap=2)
    q = Plot(b, (0, H), (0, 1.05), xlabel=r"\alpha", ylabel="K", xticks=deg[1:], yticks=[(0.5, "0.5"), (1, "1")], W=3.0,
             H=2.2)
    q.f(lambda t: K(t, t), 0, H, color="accent", width=1.2)
    q.f(lambda t: K(t, H - t), 0, H, color="ink", width=1.2)
    q.label((0.42, K(0.42, 0.42)), r"\alpha = \beta", pos="above right")
    q.label((H / 2, 0.36), r"\alpha + \beta = 90^\circ", pos="below", gap=0)
