"""N3, Chapter 5, fig:mcont-urysohn.

The function g(x) = d(x, A) / (d(x, A) + d(x, B)) for a closed square A and a closed disc B of the plane. It is
continuous, equal to 0 exactly on A and to 1 exactly on B. The figure draws its level curves g = 0.1, 0.2, 0.5, 0.8
and 0.9.

The method: for a level t < 1/2 the program goes out from the centre of A along rays and solves
(1 - t) d(x, A) = t d(x, B) by bisection; for t > 1/2 it does the same from the centre of B with the roles swapped.
The level 1/2 is solved along horizontal lines. On each ray or line the program first checks on a fine sample that
the function changes sign exactly once, so the bisection finds the only point of the level curve there.
"""

import math

from mhb.figlib import FULL, figure

AC, AH = (-1.5, 0.0), 0.5          # the square A: centre and half side
BC, BR = (1.4, 0.15), 0.55          # the disc B: centre and radius


def dA(p):
    dx, dy = max(abs(p[0] - AC[0]) - AH, 0), max(abs(p[1] - AC[1]) - AH, 0)
    return math.hypot(dx, dy)


def dB(p):
    return max(math.dist(p, BC) - BR, 0)


def g(p):
    return dA(p) / (dA(p) + dB(p))


def root(h, lo, hi):
    vals = [h(lo + (hi - lo) * k / 400) for k in range(401)]
    assert sum(1 for u, v in zip(vals, vals[1:]) if (u < 0) != (v < 0)) == 1
    for _ in range(60):
        mid = (lo + hi) / 2
        if (h(lo) < 0) == (h(mid) < 0):
            lo = mid
        else:
            hi = mid
    return (lo + hi) / 2


def level_around(t, c, near, far):
    """The level curve of the function near/(near + far) at t < 1/2, along rays from the point c."""
    pts = []
    for k in range(240):
        a = 2 * math.pi * k / 240
        u = (math.cos(a), math.sin(a))

        def h(s):
            p = (c[0] + s * u[0], c[1] + s * u[1])
            return (1 - t) * near(p) - t * far(p)

        s = root(h, 0, 6)
        pts.append((c[0] + s * u[0], c[1] + s * u[1]))
    return pts


LEVELS = {t: level_around(t, AC, dA, dB) for t in (0.1, 0.2)}
LEVELS.update({t: level_around(1 - t, BC, dB, dA) for t in (0.8, 0.9)})
for t, pts in LEVELS.items():
    assert all(abs(g(p) - t) < 1e-9 for p in pts)
YS = [-1.55 + 3.2 * k / 100 for k in range(101)]
MID = [(root(lambda x, y=y: dA((x, y)) - dB((x, y)), -1.0, 0.85), y) for y in YS]
assert all(abs(g(p) - 0.5) < 1e-9 for p in MID)
ALT = ("A shaded square A on the left and a shaded disc B on the right. Closed curves surround A and B, rounder "
       "the farther they are from the set. Between them a curve crosses the picture from top to bottom, where the "
       "function equals one half.")


@figure("n3-mcont-urysohn", size=(FULL, 2.6), alt=ALT)
def ury(c):
    c.view(-3.3, 3.2, -1.6, 1.75)
    sq = [(AC[0] - AH, AC[1] - AH), (AC[0] + AH, AC[1] - AH), (AC[0] + AH, AC[1] + AH), (AC[0] - AH, AC[1] + AH)]
    c.region(sq, color="series1", edge="series1")
    c.label(AC, "A", pos="center", size="footnotesize")
    c.region([(BC[0] + BR * math.cos(a), BC[1] + BR * math.sin(a)) for a in [k / 50 * math.pi for k in range(100)]],
             color="series2")
    c.circle(BC, BR, color="series2", width=0.8)
    c.label(BC, "B", pos="center", size="footnotesize")
    for t, pts in LEVELS.items():
        col = "series1" if t < 0.5 else "series2"
        c.path(pts, color=col, width=0.6, closed=True)
    c.path(MID, color="ink", width=0.8, dash="dashed")
    c.label(MID[-6], "g = \\tfrac12", pos="right", size="scriptsize")
    for t in (0.1, 0.2):
        p = max(LEVELS[t], key=lambda q: q[1])
        c.label(p, f"{t}", pos="above", size="scriptsize", color="series1", gap=1.2)
    for t in (0.8, 0.9):
        p = max(LEVELS[t], key=lambda q: q[1])
        c.label(p, f"{t}", pos="above", size="scriptsize", color="series2", gap=1.2)
