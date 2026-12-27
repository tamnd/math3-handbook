"""D14, Chapter 7, fig:shrp-junction. The junction with its weights, in the place of two arcs.

The program checks the six permanents of the table in the text.
"""

from itertools import permutations
from math import cos, hypot, pi, prod, sin

from mhb.figlib import FULL, figure

X = [[0, 1, -1, -1], [1, -1, 1, 1], [0, 1, 1, 2], [0, 1, 3, 0]]


def perm(out, into):
    """The permanent of X without the rows in out and the columns in into (numbers from 1)."""
    rows = [i for i in range(4) if i + 1 not in out]
    cols = [j for j in range(4) if j + 1 not in into]
    return sum(prod(X[i][j] for i, j in zip(rows, s)) for s in permutations(cols))


assert [perm(o, i) for o, i in (((), ()), ((4,), (1,)), ((1,), (4,)), ((1,), (1,)), ((4,), (4,)), ((1, 4), (1, 4)))] \
    == [0, 4, 4, 0, 0, 0]

R = 0.19
PLACE = {1: (0.0, 0.0), 2: (2.3, 1.45), 3: (2.3, -1.45), 4: (4.6, 0.0)}

ALT = ("Left: two arrows, a coloured one from u to u' and a dashed black one from v to v', with the letters e and f. Right: the "
       "junction with the vertices 1 at the left, 2 at the top, 3 at the bottom and 4 at the right. Coloured arrows go from u to 1 "
       "and from 4 to u', dashed arrows from v to 4 and from 1 to v'. The inner arrows are black and have weights: 1 to 2 has 1, 2 to 1 has 1, "
       "1 to 3 has -1, 1 to 4 has -1, 2 to 3 has 1, 3 to 2 has 1, 2 to 4 has 1, 4 to 2 has 1, 3 to 4 has 2, 4 to 3 has 3. The loop at 2 has -1 and the "
       "loop at 3 has 1.")


def bent(p, q, by, r0=R + 0.05, r1=R + 0.05):
    dx, dy = q[0] - p[0], q[1] - p[1]
    d = hypot(dx, dy)
    nx, ny = -dy / d, dx / d
    pts = [(p[0] + t * dx + 4 * by * t * (1 - t) * nx, p[1] + t * dy + 4 * by * t * (1 - t) * ny)
           for t in (i / 100 for i in range(101))]
    return [z for z in pts if hypot(z[0] - p[0], z[1] - p[1]) > r0 and hypot(z[0] - q[0], z[1] - q[1]) > r1]


def loop(p, way, r=0.27):
    cx, cy = p[0] + (R + r) * cos(way), p[1] + (R + r) * sin(way)
    pts = [(cx + r * cos(way + pi + a), cy + r * sin(way + pi + a)) for a in (0.2 + (2 * pi - 0.4) * i / 80 for i in range(81))]
    return [z for z in pts if hypot(z[0] - p[0], z[1] - p[1]) > R + 0.05]


@figure("d14-shrp-junction", size=(FULL, 2.55), alt=ALT)
def junction(c):
    # the pair of arcs
    c.arrow((-4.6, 0.7), (-3.0, 0.7), color="accent", width=1.7)
    c.arrow((-3.0, -0.7), (-4.6, -0.7), dash="dashed", width=1.2)
    c.points([(-4.7, 0.7), (-2.9, 0.7), (-2.9, -0.7), (-4.7, -0.7)], r=2.0)
    for p, t, pos in (((-4.7, 0.7), "u", "left"), ((-2.9, 0.7), "u'", "right"), ((-2.9, -0.7), "v", "right"),
                      ((-4.7, -0.7), "v'", "left"), ((-3.8, 0.75), "e", "above"), ((-3.8, -0.65), "f", "above")):
        c.label(p, t, pos=pos, size="footnotesize")
    # the arcs outside
    u, v1, u1, v = (-1.3, 0.75), (-1.3, -0.75), (5.9, 0.75), (5.9, -0.75)
    c.path(bent(u, PLACE[1], 0, 0.1), arrow="->", color="accent", width=1.7)
    c.path(bent(PLACE[4], u1, 0, R + 0.05, 0.1), arrow="->", color="accent", width=1.7)
    c.path(bent(v, PLACE[4], 0, 0.1), arrow="->", dash="dashed", width=1.2)
    c.path(bent(PLACE[1], v1, 0, R + 0.05, 0.1), arrow="->", dash="dashed", width=1.2)
    c.points([u, v1, u1, v], r=2.0)
    for p, t, pos in ((u, "u", "above"), (v1, "v'", "below"), (u1, "u'", "above"), (v, "v", "below")):
        c.label(p, t, pos=pos, size="footnotesize")
    # the arcs inside: the bend, and the place of the weight at the fraction t
    inside = {(1, 2): (0.13, 0.5), (2, 1): (0.13, 0.5), (1, 3): (0.0, 0.5), (1, 4): (0.0, 0.27), (2, 3): (0.13, 0.27),
              (3, 2): (0.13, 0.27), (2, 4): (0.13, 0.5), (4, 2): (0.13, 0.5), (3, 4): (0.13, 0.5), (4, 3): (0.13, 0.5)}
    assert set(inside) == {(i + 1, j + 1) for i in range(4) for j in range(4) if X[i][j] and i != j}
    for (i, j), (by, t) in inside.items():
        p, q = PLACE[i], PLACE[j]
        c.path(bent(p, q, by), arrow="->", width=0.9)
        dx, dy = q[0] - p[0], q[1] - p[1]
        d = hypot(dx, dy)
        off = 4 * by * t * (1 - t) + 0.17
        c.label((p[0] + t * dx - off * dy / d, p[1] + t * dy + off * dx / d), str(X[i - 1][j - 1]), pos="center",
                size="footnotesize")
    c.path(loop(PLACE[2], pi / 2), arrow="->", width=0.9)
    c.path(loop(PLACE[3], -pi / 2), arrow="->", width=0.9)
    c.label((2.3 + 0.52, 1.45 + 0.5), str(X[1][1]), pos="center", size="footnotesize")
    c.label((2.3 + 0.47, -1.45 - 0.5), str(X[2][2]), pos="center", size="footnotesize")
    for k, p in PLACE.items():
        c.circle(p, R, width=1.0, fill="white")
        c.label(p, str(k), pos="center", size="footnotesize")
    c.view(-5.1, 6.3, -2.35, 2.35)
