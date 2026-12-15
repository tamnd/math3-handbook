"""A3, Chapter 6, fig:alt-cycle-arrows. A permutation of nine points as arrows that close into cycles.

The permutation sigma of {1, ..., 9} has the bottom row 5 7 2 1 9 8 3 6 4 in two-line notation. The left panel puts the
nine points on a circle and draws an arrow from each point to its image. The right panel follows the arrows: the
program finds the cycles (1 5 9 4), (2 7 3) and (6 8), of lengths 4, 3 and 2, and draws each one as a loop in its own
colour. The order of sigma is lcm(4, 3, 2) = 12.
"""

import math

from mhb.figlib import FULL, figure

ROW = [5, 7, 2, 1, 9, 8, 3, 6, 4]
SIGMA = {i + 1: x for i, x in enumerate(ROW)}
assert sorted(ROW) == list(range(1, 10))


def cycles(p):
    seen, out = set(), []
    for i in sorted(p):
        if i in seen:
            continue
        c, j = [], i
        while j not in seen:
            seen.add(j)
            c.append(j)
            j = p[j]
        out.append(c)
    return out


CYC = cycles(SIGMA)
assert CYC == [[1, 5, 9, 4], [2, 7, 3], [6, 8]]
assert math.lcm(*map(len, CYC)) == 12
COLS = ["series1", "series2", "series3"]
COL = {x: COLS[k] for k, cyc in enumerate(CYC) for x in cyc}

ALT = ("Left: nine points numbered 1 to 9 on a circle, with an arrow from each point to its image under sigma, in "
       "three colours. Right: the same arrows sorted into three loops, a square 1, 5, 9, 4, a triangle 2, 7, 3 and "
       "a pair 6, 8, each in its own colour.")


def bent(c, p, q, colour, bend):
    mx, my = (p[0] + q[0]) / 2, (p[1] + q[1]) / 2
    dx, dy = q[0] - p[0], q[1] - p[1]
    ctrl = (mx + bend * dy, my - bend * dx)
    pts = [((1 - t) ** 2 * p[0] + 2 * t * (1 - t) * ctrl[0] + t * t * q[0],
            (1 - t) ** 2 * p[1] + 2 * t * (1 - t) * ctrl[1] + t * t * q[1]) for t in
           [0.1 + 0.8 * i / 30 for i in range(31)]]
    c.path(pts, color=colour, width=0.8, arrow="->")


@figure("a3-alt-cycle-arrows", size=(FULL, 1.9), panels=2, alt=ALT)
def arrows(a, b):
    ring = {i: (math.cos(math.radians(90 - 40 * (i - 1))), math.sin(math.radians(90 - 40 * (i - 1))))
            for i in SIGMA}
    for x, y in SIGMA.items():
        bent(a, ring[x], ring[y], COL[x], 0.08)
    for x, p in ring.items():
        a.point(p, color=COL[x])
        a.label(p, str(x), pos=math.degrees(math.atan2(p[1], p[0])), size="footnotesize")
    a.caption = "arrows"
    pos = {}
    centres = [(0.0, 0.0), (2.0, 0.0), (3.6, 0.0)]
    for k, cyc in enumerate(CYC):
        m = len(cyc)
        r = 0.7 if m > 2 else 0.45
        for j, x in enumerate(cyc):
            t = math.radians(90 - 360 * j / m) if m > 2 else math.radians(180 - 180 * j)
            pos[x] = (centres[k][0] + r * math.cos(t), centres[k][1] + r * math.sin(t))
    for x, y in SIGMA.items():
        bent(b, pos[x], pos[y], COL[x], 0.25 if len(next(c for c in CYC if x in c)) == 2 else 0.15)
    for x, p in pos.items():
        k = next(k for k, cyc in enumerate(CYC) if x in cyc)
        ang = math.degrees(math.atan2(p[1] - centres[k][1], p[0] - centres[k][0]))
        b.point(p, color=COL[x])
        b.label(p, str(x), pos=ang, size="footnotesize")
    b.caption = "cycles (1 5 9 4)(2 7 3)(6 8)"
