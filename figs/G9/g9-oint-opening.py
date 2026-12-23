"""G9, Chapter 4, fig:oint-opening. Crossings with signs in the plane and on the torus.

(a) An egg-shaped curve that runs counterclockwise and a vertical line that points up. (b) The torus as the square
[-1/2, 1/2]^2 with glued sides, the meridian x = 0 that points up, and the bent parallel (s - 0.3 sin(2 pi s),
0.27 sin(2 pi s)). The sign of a crossing is the sign of det(curve, line). The sums are 0 and 1.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure

TAU = 2 * math.pi


def oval(t):
    return np.stack([1.05 * np.cos(t) + 0.1 * np.cos(2 * t), 0.74 * np.sin(t)], axis=-1)


def bent(s):
    return np.stack([s - 0.3 * np.sin(TAU * s), 0.27 * np.sin(TAU * s)], axis=-1)


def crossings(f, t):
    """The points of the polyline f(t) with x = 0, each with the sign of det(tangent, (0, 1)), which is that of dx."""
    p, out = f(t), []
    for a, b in zip(p[:-1], p[1:]):
        if (a[0] < 0) != (b[0] < 0):
            out.append((a + (0 - a[0]) / (b[0] - a[0]) * (b - a), int(np.sign(np.linalg.det([b - a, (0, 1)])))))
    return out


T = np.linspace(0, TAU, 241)
S = np.linspace(-0.5, 0.5, 200)
TWO, THREE = crossings(oval, T), crossings(bent, S)
assert len(TWO) == 2 and sum(s for _, s in TWO) == 0
assert len(THREE) == 3 and sum(s for _, s in THREE) == 1 and np.allclose(bent(S)[-1] - bent(S)[0], (1, 0))


def head(ax, p, d, color, size):
    p, d = np.array(p, float), np.array(d, float) / np.linalg.norm(d)
    e = np.array([-d[1], d[0]])
    tip = p + size * d / 2
    ax.polygon([tip, tip - size * d + 0.5 * size * e, tip - size * d - 0.5 * size * e], fill=color, color=color, width=0.3)


ALT = ("Two panels. On the left, a closed curve crosses a vertical line that points up. The crossing at the bottom has the "
       "sign plus and the one at the top has the sign minus. On the right, a square with glued sides, a vertical line that "
       "points up and a bent curve that crosses it three times, with the signs plus, minus and plus.")


@figure("g9-oint-opening", size=(FULL * 0.86, 2.1), panels=2, share=False, alt=ALT)
def opening(a, b):
    a.view(-1.5, 1.5, -1.25, 1.25)
    a.segment((0, -1.2), (0, 1.2), color="series2", width=1.4)
    head(a, (0, 1.12), (0, 1), "series2", 0.13)
    a.path(oval(T), color="series1", width=1.4)
    for t in (0.0, math.pi):
        d = oval(t + 1e-4) - oval(t - 1e-4)
        head(a, oval(t), d, "series1", 0.13)
    for p, s in TWO:
        a.point(p, color="ink", r=2.0)
        a.label(p, "+1" if s > 0 else "-1", pos="below right" if s > 0 else "above right", gap=4)
    a.label((0, 0.12), "Z", pos="right", color="series2", gap=4)
    a.label(oval(math.pi), "X", pos="left", color="series1", gap=6)

    h = 0.5
    b.view(-0.62, 0.62, -0.56, 0.56)
    b.polygon([(-h, -h), (h, -h), (h, h), (-h, h)], color="muted", width=0.6)
    b.segment((0, -h), (0, h), color="series2", width=1.4)
    head(b, (0, 0.42), (0, 1), "series2", 0.055)
    b.path(bent(S), color="series1", width=1.4)
    for s in (-0.42, 0.42):
        head(b, bent(s), bent(s + 1e-4) - bent(s - 1e-4), "series1", 0.055)
    for (p, s), pos in zip(sorted(THREE, key=lambda it: it[0][1]), ("below left", "above right", "above right")):
        b.point(p, color="ink", r=2.0)
        b.label(p, "+1" if s > 0 else "-1", pos=pos, gap=4)
    b.label((0, -0.42), "Z", pos="right", color="series2", gap=4)
    b.label(bent(0.455), "X", pos="above", color="series1", gap=5)
