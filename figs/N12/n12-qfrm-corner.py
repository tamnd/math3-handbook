"""N12, Chapter 6, fig:qfrm-corner. The corner function w = r^(2/3) sin(2 theta / 3) at the inner corner.

(a) The level lines w = 0.1, ..., 0.9 in the L-shape, with theta in (0, 3 pi / 2) measured from the positive x axis,
by marching squares on a grid of width 1/60. (b) The densities r |grad w|^2 = (4/9) r^(1/3) and
r |D^2 w|^2 = (8/81) r^(-5/3) against r on logarithmic axes. The program checks the two formulas against centred
differences of w at a few points.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure

M = 60
XS = np.linspace(-1, 1, 2 * M + 1)


def w(x, y):
    t = math.atan2(y, x) % (2 * math.pi)
    if t > 1.5 * math.pi:
        return 0.0
    return math.hypot(x, y) ** (2 / 3) * math.sin(2 * t / 3)


F = np.array([[w(x, y) for x in XS] for y in XS])
for (x, y) in ((0.3, 0.2), (-0.5, 0.4), (-0.2, -0.6)):
    d = 1e-4
    gx = (w(x + d, y) - w(x - d, y)) / (2 * d)
    gy = (w(x, y + d) - w(x, y - d)) / (2 * d)
    r = math.hypot(x, y)
    assert abs(gx * gx + gy * gy - 4 / 9 * r ** (-2 / 3)) < 1e-6
    e = 1e-3
    wxx = (w(x + e, y) - 2 * w(x, y) + w(x - e, y)) / e**2
    wyy = (w(x, y + e) - 2 * w(x, y) + w(x, y - e)) / e**2
    wxy = (w(x + e, y + e) - w(x + e, y - e) - w(x - e, y + e) + w(x - e, y - e)) / (4 * e * e)
    assert abs(wxx + wyy) < 1e-4                                   # harmonic
    assert abs(wxx**2 + wyy**2 + 2 * wxy**2 - 8 / 81 * r ** (-8 / 3)) < 1e-3 * r ** (-8 / 3)
LEVELS = [0.1 * k for k in range(1, 10)]


def march(f, xs, ys, c):
    """The segments of the level line f = c, by marching squares on the grid f[j, i] at (xs[i], ys[j])."""
    segs = []
    for j in range(len(ys) - 1):
        for i in range(len(xs) - 1):
            corners = [(xs[i], ys[j], f[j, i]), (xs[i + 1], ys[j], f[j, i + 1]),
                       (xs[i + 1], ys[j + 1], f[j + 1, i + 1]), (xs[i], ys[j + 1], f[j + 1, i])]
            pts = []
            for a in range(4):
                x0, y0, f0 = corners[a]
                x1, y1, f1 = corners[(a + 1) % 4]
                if (f0 >= c) != (f1 >= c):          # half open, so a grid value equal to c leaves no gap
                    t = (c - f0) / (f1 - f0)
                    pts.append((x0 + t * (x1 - x0), y0 + t * (y1 - y0)))
            if len(pts) == 2:
                segs.append(pts)
            elif len(pts) == 4:
                segs.append(pts[0:2])
                segs.append(pts[2:4])
    return segs


def chain(segs):
    """Join segments with common ends into polylines."""
    key = lambda p: (round(p[0], 9), round(p[1], 9))
    ends = {}
    for k, s in enumerate(segs):
        for e in (0, 1):
            ends.setdefault(key(s[e]), []).append((k, e))
    used = [False] * len(segs)
    lines = []
    for k in range(len(segs)):
        if used[k]:
            continue
        used[k] = True
        line = [segs[k][0], segs[k][1]]
        for front in (False, True):
            while True:
                p = line[0] if front else line[-1]
                nxt = next(((m, e) for (m, e) in ends.get(key(p), []) if not used[m]), None)
                if nxt is None:
                    break
                m, e = nxt
                used[m] = True
                q = segs[m][1 - e]
                if front:
                    line.insert(0, q)
                else:
                    line.append(q)
        lines.append(line)
    return lines


ALT = ("Two panels. (a) The L-shaped region with the inner corner at the origin and nine level lines of the corner "
       "function. Each line curves around the corner from one part of the outer boundary to another: the lines "
       "for the values 0.1 to 0.6 run from the right edge to the bottom edge, and those for 0.7 to 0.9 from the top "
       "edge to the left edge; the lines for small values crowd together near the corner. (b) Logarithmic axes with r from 0.001 to "
       "1. A slowly rising line shows the energy density, which tends to 0 at the corner; a steeply falling line "
       "shows the density of the second derivatives, which grows like r to the power -5/3.")

OUTLINE = [(-1, -1), (0, -1), (0, 0), (1, 0), (1, 1), (-1, 1)]


@figure("n12-qfrm-corner", size=(FULL, 2.6), panels=2, aspect="auto", share=False, alt=ALT)
def corner(a, b):
    a.aspect = "equal"
    a.region(OUTLINE, color="series1", k=0.93)
    a.polygon(OUTLINE, color="ink", width=1.0)
    for lev in LEVELS:
        for line in chain(march(F, XS, XS, lev)):
            a.path(line, color="series1", width=0.7)
    a.point((0, 0), color="ink", r=1.4)
    a.caption = r"level lines of $w$"

    b.axes(-3, 0, -1.6, 4.2, xlabel=r"r", ylabel="", xticks=[-3, -2, -1, 0],
           xticklabels=[r"$10^{-3}$", r"$10^{-2}$", r"$10^{-1}$", r"$1$"], yticks=[-1, 0, 1, 2, 3, 4],
           yticklabels=[r"$10^{-1}$", r"$1$", r"$10$", r"$10^{2}$", r"$10^{3}$", r"$10^{4}$"], origin=(-3, -1.6),
           over=0.2)
    lg = math.log10
    b.function(lambda s: lg(4 / 9) + s / 3, -3, 0, n=20, color="series1")
    b.function(lambda s: lg(8 / 81) - 5 * s / 3, -3, 0, n=20, color="series2")
    b.label((-1.0, lg(4 / 9) - 1 / 3), r"r |\nabla w|^2", pos="below", size="scriptsize", color="series1")
    b.label((-1.6, lg(8 / 81) + 1.6 * 5 / 3), r"r |D^2 w|^2", pos="right", size="scriptsize", color="series2",
            gap=6)
    b.caption = "densities"
