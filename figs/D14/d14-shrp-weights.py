"""D14, Chapter 7, fig:shrp-weights. An arc of weight 6 from arcs of weight 1.

The program counts the ways from each vertex to v, and checks that the 6 x 6 matrix of the graph (with u = v) has the permanent 6.
"""

from itertools import permutations
from math import cos, hypot, pi, prod, sin

from mhb.figlib import FULL, figure

ARCS = [("u", "a2"), ("u", "a1"), ("a2", "a1"), ("a2", "b2"), ("b2", "a1"), ("a1", "a0"), ("a1", "b1"), ("b1", "a0"), ("a0", "v")]
NEW = ["a2", "b2", "a1", "b1", "a0"]


def ways(x):
    return 1 if x == "v" else sum(ways(b) for a, b in ARCS if a == x)


assert [ways(x) for x in ("a2", "a1", "a0", "u")] == [4, 2, 1, 6]
NAMES = ["u", *NEW]
M = [[int((a, "v" if b == "u" else b) in ARCS or a == b != "u") for b in NAMES] for a in NAMES]
assert sum(prod(M[i][s[i]] for i in range(6)) for s in permutations(range(6))) == 6

R = 0.21
PLACE = {"u": (0.0, 0.0), "a2": (1.9, 0.0), "b2": (2.95, 0.95), "a1": (4.0, 0.0), "b1": (5.05, 0.95), "a0": (6.1, 0.0), "v": (7.9, 0.0)}

ALT = ("A graph from left to right: the dot u, the circles a2, a1 and a0 in a row, and the dot v. Between a2 and a1 stands the circle b2 "
       "above the row, and b1 stands above between a1 and a0. Black arrows go from a2 to a1, from a2 to b2 and from b2 to a1, "
       "in the same way from a1 to a0 with b1, and from a0 to v. Two coloured arrows start at u: a straight one to a2 and one to a1 that is "
       "bent below a2. Each circle has a small grey loop. The coloured numbers 4, 2 and 1 stand above a2, a1 and a0.")


def bent(p, q, by, r0=R + 0.05, r1=R + 0.05):
    dx, dy = q[0] - p[0], q[1] - p[1]
    d = hypot(dx, dy)
    nx, ny = -dy / d, dx / d
    pts = [(p[0] + t * dx + 4 * by * t * (1 - t) * nx, p[1] + t * dy + 4 * by * t * (1 - t) * ny)
           for t in (i / 100 for i in range(101))]
    return [z for z in pts if hypot(z[0] - p[0], z[1] - p[1]) > r0 and hypot(z[0] - q[0], z[1] - q[1]) > r1]


def loop(p, way, r=0.17):
    cx, cy = p[0] + (R + r) * cos(way), p[1] + (R + r) * sin(way)
    pts = [(cx + r * cos(way + pi + a), cy + r * sin(way + pi + a)) for a in (0.2 + (2 * pi - 0.4) * i / 80 for i in range(81))]
    return [z for z in pts if hypot(z[0] - p[0], z[1] - p[1]) > R + 0.04]


@figure("d14-shrp-weights", size=(FULL, 1.55), alt=ALT)
def weights(c):
    for a, b in ARCS:
        by = -0.85 if (a, b) == ("u", "a1") else 0.0
        c.path(bent(PLACE[a], PLACE[b], by, 0.1 if a == "u" else R + 0.05, 0.1 if b == "v" else R + 0.05), arrow="->",
               color="accent" if a == "u" else "ink", width=1.7 if a == "u" else 1.0)
    for x in NEW:
        c.path(loop(PLACE[x], pi / 2 if x[0] == "b" else -pi / 2), color="muted", width=0.7, arrow="->")
        c.circle(PLACE[x], R, width=1.0, fill="white")
        c.label(PLACE[x], f"{x[0]}_{x[1]}", pos="center", size="footnotesize")
    for x in ("a2", "a1", "a0"):
        c.label((PLACE[x][0], 0.45), str(ways(x)), pos="center", color="accent", size="footnotesize")
    c.points([PLACE["u"], PLACE["v"]], r=2.2)
    c.label(PLACE["u"], "u", pos="left")
    c.label(PLACE["v"], "v", pos="right")
    c.view(-0.4, 8.3, -1.0, 1.65)
