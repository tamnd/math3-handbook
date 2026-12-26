"""D14, Chapter 7, fig:shrp-covers. The directed graph of a 3 x 3 matrix and its three cycle covers.

The program finds the covers as permutations that use only arcs of the graph, and checks that there are three.
"""

from itertools import permutations
from math import cos, hypot, pi, sin

from mhb.figlib import FULL, figure

M = [[1, 1, 1], [1, 0, 1], [1, 1, 0]]
FOUND = [s for s in permutations(range(3)) if all(M[i][s[i]] for i in range(3))]
assert FOUND == [(0, 2, 1), (1, 2, 0), (2, 0, 1)]
PLACE = [(0.0, 1.0), (0.95, -0.6), (-0.95, -0.6)]
R = 0.24

ALT = ("Four drawings of a graph with the vertices 1 at the top, 2 at the lower right and 3 at the lower left, as circles with "
       "their numbers. The first drawing has all arcs in black: a loop at 1 and two bent arrows in opposite directions between each two "
       "vertices. The other three drawings show one cycle cover each with thick coloured arrows. The first cover is the "
       "loop at 1 and the arrows from 2 to 3 and back, the second is 1 to 2 to 3 to 1, and the third is 1 to 3 to 2 to 1.")


def bent(p, q, by=0.2, gap=R + 0.05):
    """The points of a bent way from p to q that leaves room for the circles; it bends to the left."""
    dx, dy = q[0] - p[0], q[1] - p[1]
    d = hypot(dx, dy)
    nx, ny = -dy / d, dx / d
    pts = [(p[0] + t * dx + 4 * by * t * (1 - t) * nx, p[1] + t * dy + 4 * by * t * (1 - t) * ny)
           for t in (i / 60 for i in range(61))]
    return [z for z in pts if min(hypot(z[0] - p[0], z[1] - p[1]), hypot(z[0] - q[0], z[1] - q[1])) > gap]


def loop(p, r=0.26):
    centre = (p[0], p[1] + R + r - 0.02)
    pts = [(centre[0] + r * sin(a), centre[1] - r * cos(a)) for a in (0.5 + (2 * pi - 1.0) * i / 60 for i in range(61))]
    return [z for z in pts if hypot(z[0] - p[0], z[1] - p[1]) > R + 0.05]


@figure("d14-shrp-covers", size=(FULL, 1.55), alt=ALT)
def covers(c):
    for k, cover in enumerate([None, *FOUND]):
        at = [(x + 3.0 * k + (0.35 if k else 0), y) for x, y in PLACE]
        for i in range(3):
            for j in range(3):
                if M[i][j] and (cover is None or cover[i] == j):
                    pts = loop(at[i]) if i == j else bent(at[i], at[j])
                    c.path(pts, arrow="->", color="ink" if cover is None else "accent", width=1.0 if cover is None else 1.8)
        for i in range(3):
            c.circle(at[i], R, width=1.0, fill="white")
            c.label(at[i], str(i + 1), pos="center", size="footnotesize")
    c.view(-1.35, 10.75, -1.05, 1.85)
