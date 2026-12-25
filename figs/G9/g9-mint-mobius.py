"""G9, Chapter 3, fig:mint-mobius. The core of a Moebius band, of an annulus, and three curves in the Klein bottle.

(a), (b) The strips 0 <= t <= 2 pi, |v| <= 1. In (a) the ends are glued by v -> -v, in (b) by v -> v. The push of the core
v = 0 is 0.62 cos(t/2) in (a) and 0.45 in (b). (c) The Klein bottle R^2/G with a(x, y) = (x + 1, y), b(x, y) = (-x, y + 1),
cut open along x = -1/4 and y = -1/2. The program checks that the pushes close, that they meet the core once and not at all,
and that a and b glue the edges as the marks say.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure
from mhb.figlib.tikz import tint

T = np.linspace(0, 2 * math.pi, 161)
PUSH = 0.62 * np.cos(T / 2)
assert np.isclose(PUSH[-1], -PUSH[0]) and np.count_nonzero(np.diff(np.sign(PUSH + 1e-9))) == 1


def glued(x):
    """The point of the top edge, in [-1/4, 3/4), that b and powers of a identify with (x, -1/2)."""
    return (-x + 0.25) % 1 - 0.25


XS = np.linspace(-0.24, 0.24, 9)
assert np.allclose(glued(XS), -XS) and np.allclose(glued(XS + 0.5), 0.5 - XS)      # each half is glued with a turn
assert np.isclose(glued(0.0), 0.0) and np.isclose(glued(0.5), 0.5)                  # so x = 0 and x = 1/2 close


def heads(ax, p, q, n, size=0.09, at=0.5):
    """n arrow heads on the edge from p to q: edges with equal marks are glued."""
    p, q = np.array(p, float), np.array(q, float)
    d = (q - p) / np.linalg.norm(q - p)
    e = np.array([-d[1], d[0]])
    for k in range(n):
        tip = p + at * (q - p) + (0.6 + k - (n - 1) / 2) * size * d
        ax.polygon([tip, tip - size * d + 0.55 * size * e, tip - size * d - 0.55 * size * e], fill="ink", color="ink", width=0.3)


ALT = ("Three panels. On the left, a strip with opposite arrows on its ends: a curve starts above the middle line, "
       "crosses it once and ends below it. In the middle, a strip with equal arrows: a curve runs beside the middle "
       "line. On the right, a square with two vertical lines and one horizontal line that crosses both. The left and "
       "the right side of the square have equal arrows. On the top and the bottom side the arrows are opposite, in "
       "the left half and in the right half separately.")


@figure("g9-mint-mobius", size=(FULL * 0.9, 1.6), panels=3, share=False, ratios=(1.25, 1.25, 1.0), alt=ALT)
def mobius(a, b, c):
    long, h = 2.0, 0.62
    for ax, turn in ((a, True), (b, False)):
        ax.view(-0.1, long + 0.1, -1.0, 1.0)
        ax.path([(0, -h), (long, -h), (long, h), (0, h)], color=None, closed=True, fill=tint("series2", 0.88))
        for v in (-h, h):
            ax.segment((0, v), (long, v), color="muted", width=0.7)
        for x in (0, long):
            ax.segment((x, -h), (x, h), color="ink", width=0.7)
        heads(ax, (0, -h), (0, h), 1, at=0.27)
        heads(ax, *(((long, h), (long, -h)) if turn else ((long, -h), (long, h))), 1, at=0.27 if not turn else 0.27)
        ax.segment((0, 0), (long, 0), color="series2", width=1.5)
        push = PUSH * h if turn else np.full(len(T), 0.45 * h)
        ax.path(list(zip(long * T / (2 * math.pi), push)), color="series1", width=1.5)
    a.point((long / 2, 0), color="ink", r=2.0)
    a.label((0.3 * long, 0), "C", pos="below", color="series2", gap=4)
    b.label((0.3 * long, 0), "C", pos="below", color="series2", gap=4)
    l, r, s = -0.25, 0.75, 0.5
    c.view(l - 0.1, r + 0.1, -s - 0.2, s + 0.2)
    c.path([(l, -s), (r, -s), (r, s), (l, s)], color="ink", width=0.7, closed=True, fill=tint("series2", 0.88))
    k = 0.05
    for x in (l, r):
        heads(c, (x, -s), (x, s), 1, size=k, at=0.25)
    heads(c, (l, -s), (0.25, -s), 2, size=k, at=0.25)
    heads(c, (0.25, s), (l, s), 2, size=k, at=0.25)
    heads(c, (0.25, -s), (r, -s), 3, size=k, at=0.25)
    heads(c, (r, s), (0.25, s), 3, size=k, at=0.25)
    c.segment((l, 0), (r, 0), color="series2", width=1.5)
    c.segment((0, -s), (0, s), color="series1", width=1.5)
    c.segment((0.5, -s), (0.5, s), color="series1", width=1.5)
    c.point((0, 0), color="ink", r=2.0)
    c.point((0.5, 0), color="ink", r=2.0)
    c.label((0, -0.25), "A", pos="right", color="series1", gap=3)
    c.label((0.5, -0.25), "A'", pos="right", color="series1", gap=2)
    c.label((0.25, 0), "B", pos="above", color="series2", gap=3)
