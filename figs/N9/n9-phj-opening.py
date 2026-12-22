"""N9, Chapter 9, fig:phj-opening. Fronts that start from an ellipse with the speed 1.

The ellipse is (2 cos th, sin th). With w = sqrt(4 sin^2 th + cos^2 th) the front at the time s inside is
(cos th (2 - s/w), sin th (1 - 2s/w)), and only the points with w >= 2s count: the others have crossed the long axis.
The program checks that each front point has the distance s to the ellipse, and that inside the distance of (x, 0) is
sqrt(1 - x^2/3) for |x| <= 3/2.
"""

import math

from mhb.figlib import FULL, figure

N = 720
ELL = [(2 * math.cos(2 * math.pi * k / N), math.sin(2 * math.pi * k / N)) for k in range(N)]


def w(th):
    return math.sqrt(4 * math.sin(th) ** 2 + math.cos(th) ** 2)


def front(th, s):
    """The point at the signed distance s along the inward normal."""
    return (math.cos(th) * (2 - s / w(th)), math.sin(th) * (1 - 2 * s / w(th)))


def dist(p):
    k = min(range(N), key=lambda i: math.dist(p, ELL[i]))
    lo, hi = 2 * math.pi * (k - 1) / N, 2 * math.pi * (k + 1) / N
    for _ in range(80):
        a, b = lo + (hi - lo) / 3, hi - (hi - lo) / 3
        fa, fb = (math.dist(p, (2 * math.cos(t), math.sin(t))) for t in (a, b))
        lo, hi = (lo, b) if fa < fb else (a, hi)
    return math.dist(p, (2 * math.cos(lo), math.sin(lo)))


def arcs(s):
    """The front at the time s inside: one closed curve, or an upper and a lower arc."""
    if s <= 0.5:
        return [[front(2 * math.pi * k / N, s) for k in range(N + 1)]]
    t0 = math.asin(math.sqrt((4 * s * s - 1) / 3))
    ths = [t0 + (math.pi - 2 * t0) * k / 200 for k in range(201)]
    up = [front(t, s) for t in ths]
    assert abs(up[0][1]) < 1e-12 and abs(s * s - (1 - up[0][0] ** 2 / 3)) < 1e-12
    return [up, [(x, -y) for x, y in up]]


for s in (0.25, 0.5, 0.75):
    for arc in arcs(s):
        assert all(abs(dist(p) - s) < 1e-7 for p in arc[::37])
OUT = [front(2 * math.pi * k / N, -0.5) for k in range(N + 1)]
assert all(abs(dist(p) - 0.5) < 1e-7 for p in OUT[::37])
for x in (0.0, 0.6, 1.2, 1.5):
    assert abs(dist((x, 0)) - math.sqrt(1 - x * x / 3)) < 1e-7

ALT = ("A thick ellipse twice as wide as high. One thin smooth oval runs around it outside. Three thin fronts lie inside. "
       "The innermost one has two sharp corners, on the long axis. A thick segment on the long axis joins the two "
       "places where the corners begin, and the center is marked.")


@figure("n9-phj-opening", size=(FULL * 0.85, 2.1), alt=ALT)
def opening(c):
    c.path(OUT, color="series1", width=0.6)
    for s in (0.25, 0.5, 0.75):
        for arc in arcs(s):
            c.path(arc, color="series1", width=0.6)
    c.path(ELL + ELL[:1], color="ink", width=1.6)
    c.segment((-1.5, 0), (1.5, 0), color="accent", width=1.6)
    c.point((0, 0), color="accent", r=1.7)
    c.label((0, 0), "u = 1", pos="above", color="accent", size="scriptsize", gap=3, halo=True)
    c.label((0, 1), "u = 0", pos="above", size="scriptsize", gap=2, halo=True)
