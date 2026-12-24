"""G9, Chapter 7, fig:hndl-slide. A slide of the strip h_i over the strip h_j on a disc.

Both strips are bent like arches over the edge y = 0 of the disc. (a) The feet are in the order i, i, j, j. (b) One end of h_i lies
on the outer edge of h_j, near the belt sphere, which consists of the middle points of the two edges of h_j. (c) The end has come
down beside the other foot of h_j, and the order is i, j, j, i. The program checks that the strips do not meet.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure

R0, R1, HALF = 0.42, 0.78, 0.17
LEFT = -1.95                                                   # the foot of h_i that stays

ALT = ("Three panels. Each shows a disc and two strips over its edge. In the first the two arches stand side by side. In the second "
       "the right end of the left strip has moved up to the top of the other strip. In the third it has come down on the other "
       "side, and the first strip is a large arch over the second one.")


def bezier(p, d0, q, d1):
    """The curve from p with the direction d0 to q, where it arrives against the direction d1, with its left normals."""
    s = np.linspace(0, 1, 81)[:, None]
    p, q = np.asarray(p, float), np.asarray(q, float)
    c1, c2 = p + d0, q + d1
    x = (1 - s) ** 3 * p + 3 * s * (1 - s) ** 2 * c1 + 3 * s * s * (1 - s) * c2 + s ** 3 * q
    d = 3 * (1 - s) ** 2 * (c1 - p) + 6 * s * (1 - s) * (c2 - c1) + 3 * s * s * (q - c2)
    d /= np.linalg.norm(d, axis=1)[:, None]
    return x, np.stack([-d[:, 1], d[:, 0]], axis=1)


UP = np.array([0, 1.0])


def first(step):
    if step == 0:
        x, n = bezier((LEFT, 0), 0.85 * UP, (-1.02, 0), 0.85 * UP)
        return x + HALF * n, x - HALF * n
    if step == 2:
        x, n = bezier((LEFT, 0), 2.05 * UP, (1.12, 0), 2.05 * UP)
        return x + HALF * n, x - HALF * n
    a = math.radians(106)
    e = np.array([math.cos(a), math.sin(a)])
    x, n = bezier((LEFT, 0), 1.35 * UP, R1 * e, 0.72 * e)
    left, right = x + HALF * n, x - HALF * n
    w = math.asin(HALF / R1)
    for c, b in ((left, a - w), (right, a + w)):
        k = np.linspace(0, 1, 81)[:, None] ** 4
        c += k * (R1 * np.array([math.cos(b), math.sin(b)]) - c[-1])
    return left, right


for step in range(3):
    for c in first(step):
        r = np.hypot(c[:, 0], c[:, 1])
        assert r.min() > R1 - 1e-9 and (step == 1 or r.min() > R1 + 0.03)


def draw(ax, step):
    ax.view(-2.45, 1.65, -0.6, 1.78)
    ax.region([(-2.45, 0), (1.65, 0), (1.65, -0.6), (-2.45, -0.6)], color="muted", k=0.84)
    ax.segment((-2.45, 0), (1.65, 0), color="muted", width=1.0)
    t = np.radians(np.linspace(0, 180, 91))
    ring = lambda r: np.stack([r * np.cos(t), r * np.sin(t)], axis=1)
    ax.region(np.concatenate([ring(R0), ring(R1)[::-1]]), color="series1", k=0.76)
    left, right = first(step)
    ax.region(np.concatenate([left, right[::-1]]), color="series2", k=0.72)
    for r in (R0, R1):
        ax.path(ring(r), color="series1", width=1.1)
    for c in (left, right):
        ax.path(c, color="series2", width=1.1)
    if step == 1:
        arc = [math.atan2(p[1], p[0]) for p in (left[-1], right[-1])]
        ax.path([(R1 * math.cos(x), R1 * math.sin(x)) for x in np.linspace(*arc, 15)], color="series2", width=2.0)
    else:
        ax.segment(left[-1], right[-1], color="series2", width=2.0)
    for r in (R0, R1):
        ax.point((0, r), color="ink", r=2.0)
    k = {0: 28, 1: 26, 2: 22}[step]
    ax.label(left[k], "h_i", pos="above left", color="series2", gap=3)
    a = 0.6 if step < 2 else 2.4
    ax.label((R1 * math.cos(a), R1 * math.sin(a)), "h_j", pos="right" if step < 2 else "above left", color="series1", gap=3)
    ax.label((-0.2, -0.32), "D", pos="center")


@figure("g9-hndl-slide", size=(FULL, 1.3), panels=3, share=True, alt=ALT)
def slide(a, b, c):
    for step, ax in enumerate((a, b, c)):
        draw(ax, step)
