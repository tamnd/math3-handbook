"""N20, Chapter 7, fig:isop-bubble. Standard double bubbles in the plane for the areas 1, 1 and for the areas 4, 1.

Let the corners be (0, h) and (0, -h), and let the wall be seen from its center under the half-angle w. Then the radii are h / sin(60 + w)
for the small region, h / sin(60 - w) for the large one and h / sin(w) for the wall. The program finds w and h from the two areas, and
checks 1/r1 = 1/r2 + 1/r3, the areas by counting points and the three angles at the corner.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure, tint

D = math.radians


def segment(r, half):
    return r * r * (half - math.sin(half) * math.cos(half))


def areas(w):
    small = segment(1 / math.sin(D(60) + w), D(120) - w)
    large = segment(1 / math.sin(D(60) - w), D(120) + w)
    lens = segment(1 / math.sin(w), w) if w > 0 else 0.0
    return large - lens, small + lens


def solve(ratio):
    lo, hi = 0.0, D(59)
    for _ in range(80):
        m = (lo + hi) / 2
        big, small = areas(m)
        lo, hi = (m, hi) if big / small < ratio else (lo, m)
    w = lo if ratio > 1 else 0.0
    return w, 1 / math.sqrt(areas(w)[1])


def arcs(w, h, n=61):
    """The arcs from (0, h) to (0, -h): small on the right, large on the left, wall."""
    out = []
    for side, a in ((1, D(60) + w), (-1, D(60) - w)):
        c, r, half = side * h / math.tan(a), h / math.sin(a), math.pi - a
        t = np.linspace(half, -half, n)
        out.append(np.stack([c + side * r * np.cos(t), r * np.sin(t)], axis=1))
    if w > 1e-9:
        t = np.linspace(w, -w, n)
        out.append(np.stack([h / math.tan(w) - h / math.sin(w) * np.cos(t), h / math.sin(w) * np.sin(t)], axis=1))
    else:
        out.append(np.stack([np.zeros(n), np.linspace(h, -h, n)], axis=1))
    return out


def inside(poly, x, y):
    c = np.zeros(x.shape, dtype=bool)
    for (x0, y0), (x1, y1) in zip(poly, np.roll(poly, -1, axis=0)):
        if y0 != y1:
            c ^= ((y0 > y) != (y1 > y)) & (x < (x1 - x0) * (y - y0) / (y1 - y0) + x0)
    return c


BOTH = []
for ratio in (1, 4):
    w, h = solve(ratio)
    r1, r2 = h / math.sin(D(60) + w), h / math.sin(D(60) - w)
    assert abs(1 / r1 - 1 / r2 - math.sin(w) / h) < 1e-9
    fine = arcs(w, h, 4001)
    d = [(p[1] - p[0]) / np.linalg.norm(p[1] - p[0]) for p in fine]
    for i in range(3):
        assert abs(math.degrees(math.acos(d[i] @ d[(i + 1) % 3])) - 120) < 0.1
    g = np.arange(-3, 2, 0.01) + 0.005
    x, y = np.meshgrid(g, g)
    for k, want in ((0, 1), (1, ratio)):
        got = inside(np.vstack([arcs(w, h)[k], arcs(w, h)[2][::-1]]), x, y).sum() * 1e-4
        assert abs(got - want) < 0.02 * want, (got, want)
    BOTH.append((w, h, r1, r2))
assert abs(BOTH[0][2] - BOTH[0][3]) < 1e-9
ALT = ("In (a) two equal round regions that share a straight vertical wall. In (b) a large round region on the left and a small one on "
       "the right. The wall between them is an arc that bends to the left, into the large region. At the upper corner of each picture "
       "short straight lines show the three directions of the arcs, with angles of 120 degrees.")


@figure("n20-isop-bubble", size=(FULL * 0.8, 1.9), panels=2, share=True, ratios=(1, 1.25), alt=ALT)
def draw(a, b):
    for ax, (w, h, r1, r2), ratio in ((a, BOTH[0], 1), (b, BOTH[1], 4)):
        small, large, wall = arcs(w, h)
        for p, k in ((small, 0.65), (large, 0.85)):
            loop = np.vstack([p, wall[::-1]])
            ax.region(loop, color="accent", k=k)
        for p in (small, large, wall):
            ax.path(p, color="accent", width=1.2)
        fine = arcs(w, h, 4001)
        for p in fine:
            d = (p[1] - p[0]) / np.linalg.norm(p[1] - p[0])
            ax.segment(p[0], p[0] + 0.42 * d, color="ink", width=0.7, dash="dashed")
        ax.point((0, h), color="ink", r=1.5)
        ax.label((float(small[:, 0].max()) / 2, 0), "1", pos="center")
        ax.label((float(large[:, 0].min()) * 0.6, 0), str(ratio), pos="center")
