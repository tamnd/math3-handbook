"""A15, Chapter 1, fig:prim-regular. The Cayley graph of S_3 with a left translation and a right translation.

The program multiplies the permutations, and it checks that the left translation by b keeps both kinds of edges and
that the right translation by b keeps the dashed lines and turns the solid arrows round."""

import math
from itertools import permutations

from mhb.figlib import FULL, figure


def mul(g, h):
    """First h, then g."""
    return tuple(g[i] for i in h)


E, A, B = (0, 1, 2), (1, 2, 0), (1, 0, 2)
AA = mul(A, A)
NAME = {E: "1", A: "a", AA: "a^2", B: "b", mul(A, B): "ab", mul(AA, B): "a^2b"}
assert set(NAME) == set(permutations(range(3)))
OUTER, INNER = [E, A, AA], [B, mul(A, B), mul(AA, B)]
ANGLE = [90, 210, 330]
POS = {}
for ring, radius in ((OUTER, 2.0), (INNER, 0.85)):
    for g, t in zip(ring, ANGLE):
        POS[g] = (radius * math.cos(math.radians(t)), radius * math.sin(math.radians(t)))
SOLID = {(x, mul(x, A)) for x in NAME}
DASHED = {(x, mul(x, B)) for x in NAME}
LEFT = {x: mul(B, x) for x in NAME}
RIGHT = {x: mul(x, B) for x in NAME}
assert {(LEFT[x], LEFT[y]) for x, y in SOLID} == SOLID and {(LEFT[x], LEFT[y]) for x, y in DASHED} == DASHED
assert {LEFT[x] for x in OUTER} == set(INNER)
assert {(RIGHT[y], RIGHT[x]) for x, y in SOLID} == SOLID and {(x, RIGHT[x]) for x in NAME} == DASHED

ALT = ("The same graph two times. The outer triangle has the corners 1, a and a squared, the inner triangle b, ab and a "
       "squared b. Solid arrows go from 1 to a, from a to a squared and back to 1, and in the other sense from b to a squared "
       "b, to ab and back to b. Dashed lines join 1 and b, a and ab, a squared and a squared b. Left: thick double arrows "
       "between 1 and b, a and a squared b, a squared and ab. Right: thick double arrows along the three dashed lines.")


def cutoff(p, q, r):
    d = math.dist(p, q)
    u = ((q[0] - p[0]) / d, (q[1] - p[1]) / d)
    return (p[0] + r * u[0], p[1] + r * u[1]), (q[0] - r * u[0], q[1] - r * u[1])


def bowed(p, q, h):
    """A curve from p to q with the height h on the left side."""
    d = math.dist(p, q)
    n = ((p[1] - q[1]) / d, (q[0] - p[0]) / d)
    ts = [k / 24 for k in range(25)]
    return [(p[0] + t * (q[0] - p[0]) + 4 * h * t * (1 - t) * n[0],
             p[1] + t * (q[1] - p[1]) + 4 * h * t * (1 - t) * n[1]) for t in ts]


def graph(c, f, bend):
    for x, y in sorted(SOLID):
        p, q = cutoff(POS[x], POS[y], 0.1)
        c.arrow(p, q, width=0.8)
    for x, y in sorted(DASHED):
        if x < y:
            c.segment(POS[x], POS[y], dash="dashed", width=0.8)
    for x in OUTER:
        p, q = cutoff(POS[x], POS[f[x]], 0.13)
        c.path(bowed(p, q, bend[x]), color="accent", width=1.6, arrow="<->")
    side = {E: "above", A: "below left", AA: "below right", B: "right", INNER[1]: "above left", INNER[2]: "above right"}
    for x, name in NAME.items():
        c.point(POS[x], name, pos=side[x], size="footnotesize", r=2.0)


@figure("a15-prim-regular", size=(FULL, 2.5), panels=2, alt=ALT)
def regular(a, b):
    graph(a, LEFT, {E: 0.16, A: -0.05, AA: 0.05})
    a.caption = "$x \\mapsto bx$"
    graph(b, RIGHT, {E: 0.16, A: 0.16, AA: 0.16})
    b.caption = "$x \\mapsto xb$"
