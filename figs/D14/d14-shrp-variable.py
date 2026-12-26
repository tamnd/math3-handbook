"""D14, Chapter 7, fig:shrp-variable. The graph of a variable with p = 3 and q = 2, and its two cycle covers.

The program builds the matrix of the graph and checks with all permutations that there are exactly two covers.
"""

from itertools import permutations
from math import cos, hypot, pi, sin

from mhb.figlib import FULL, figure

# vertex 0 is the base; 1 and 2 are on the true cycle, 3 on the false cycle
TRUE = [(0, 1), (1, 2), (2, 0)]
FALSE = [(0, 3), (3, 0)]
LOOPS = [(1, 1), (2, 2), (3, 3)]
ARCS = TRUE + FALSE + LOOPS
FOUND = [set(enumerate(s)) for s in permutations(range(4)) if all((i, j) in ARCS for i, j in enumerate(s))]
assert len(FOUND) == 2
assert set(TRUE) | {(3, 3)} in FOUND and set(FALSE) | {(1, 1), (2, 2)} in FOUND

R = 0.13
PLACE = [(0.0, 0.0), (-1.15, 0.72), (-1.15, -0.72), (1.1, 0.0)]
OUT = [None, pi / 2, -pi / 2, 0.0]  # the direction of the loops

ALT = ("Three drawings of one graph with four vertices. The base is a black dot in the middle, and the other vertices are "
       "circles. At the left of the base is a cycle with three arrows through two circles with the label p = 3. At the right is a "
       "cycle with two arrows through one circle with the label q = 2. Each circle has a loop. The first drawing has all "
       "arrows in black. The second shows in thick colour the three arrows of the true cycle and the loop of the circle at the right, the "
       "third the two arrows of the false cycle and the loops of the two circles at the left. The arrows that a cover does not "
       "use are light grey there. Below stand the words all arcs, true and false.")


def bent(p, q, by):
    dx, dy = q[0] - p[0], q[1] - p[1]
    d = hypot(dx, dy)
    nx, ny = -dy / d, dx / d
    pts = [(p[0] + t * dx + 4 * by * t * (1 - t) * nx, p[1] + t * dy + 4 * by * t * (1 - t) * ny)
           for t in (i / 60 for i in range(61))]
    return [z for z in pts if min(hypot(z[0] - p[0], z[1] - p[1]), hypot(z[0] - q[0], z[1] - q[1])) > R + 0.05]


def loop(p, way, r=0.23):
    cx, cy = p[0] + (R + r) * cos(way), p[1] + (R + r) * sin(way)
    pts = [(cx + r * cos(way + pi + a), cy + r * sin(way + pi + a)) for a in (0.2 + (2 * pi - 0.4) * i / 80 for i in range(81))]
    return [z for z in pts if hypot(z[0] - p[0], z[1] - p[1]) > R + 0.05]


@figure("d14-shrp-variable", size=(FULL, 1.6), alt=ALT)
def variable(c):
    for k, cover in enumerate([None, set(TRUE) | {(3, 3)}, set(FALSE) | {(1, 1), (2, 2)}]):
        at = [(x + 3.75 * k, y) for x, y in PLACE]
        for i, j in sorted(ARCS, key=lambda a: cover is not None and a in cover):
            used = cover is not None and (i, j) in cover
            pts = loop(at[i], OUT[i]) if i == j else bent(at[i], at[j], 0.32 if (i, j) in FALSE else -0.2)
            c.path(pts, arrow="->", color="ink" if cover is None else "accent" if used else "light",
                   width=1.9 if used else 1.0)
        c.point(at[0], r=3.0)
        for i in (1, 2, 3):
            c.circle(at[i], R, width=1.0, fill="white")
        if k == 0:
            c.label((-0.78, 0), "p = 3", pos="center", size="footnotesize")
            c.label((0.55, 0), "q = 2", pos="center", size="footnotesize")
        c.text((at[0][0], -1.62), ["all arcs", "true", "false"][k], size="footnotesize")
    c.view(-1.6, 9.5, -1.8, 1.4)
