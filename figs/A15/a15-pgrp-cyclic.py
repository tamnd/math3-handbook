"""A15, Chapter 2, fig:pgrp-cyclic. The Cayley graphs of D_8, SD_16 and Q_16 for the generators r and s.

The elements are the pairs (i, j) for r^i s^j with r^8 = 1, s r s^(-1) = r^u and s^2 = r^e. The arrows are the right multiplications."""

import math

from mhb.figlib import FULL, figure, tint

GROUPS = {"D_8": (-1, 0), "SD_{16}": (3, 0), "Q_{16}": (-1, 4)}


def mul(g, a, b):
    u, e = GROUPS[g]
    i = a[0] + (u * b[0] if a[1] else b[0])
    return ((i + e * a[1] * b[1]) % 8, (a[1] + b[1]) % 2)


ELEMS = [(i, j) for j in (0, 1) for i in range(8)]
for g in GROUPS:
    assert all(mul(g, mul(g, a, b), c) == mul(g, a, mul(g, b, c)) for a in ELEMS for b in ELEMS for c in ELEMS)
STEP = {g: (mul(g, (0, 1), (1, 0))[0], mul(g, (0, 1), (0, 1))[0]) for g in GROUPS}
assert STEP == {"D_8": (7, 0), "SD_{16}": (3, 0), "Q_{16}": (7, 4)}
OUT, IN, D = 1.0, 0.62, 0.075


def at(a):
    t = math.radians(90 - 45 * a[0])
    r = IN if a[1] else OUT
    return (r * math.cos(t), r * math.sin(t))


def between(p, q, bend=0.0):
    """The points of the way from p to q, from the rim of a disk to the rim of the other one, bent to the left by bend."""
    m = ((p[0] + q[0]) / 2 - bend * (q[1] - p[1]), (p[1] + q[1]) / 2 + bend * (q[0] - p[0]))
    way = [tuple((1 - t) ** 2 * x + 2 * t * (1 - t) * y + t * t * z for x, y, z in zip(p, m, q))
           for t in (k / 60 for k in range(61))]
    return [w for w in way if math.dist(w, p) > D and math.dist(w, q) > D]


ALT = ("Three graphs, each with an outer ring of eight points, the powers of r, and an inner ring of eight points. In each one the solid "
       "arrows of the outer ring go clockwise from each point to the next one. In D8 the inner arrows go counterclockwise to the next "
       "point, and a dashed line joins each outer point with the inner point beside it. In SD16 the inner arrows form a star "
       "with steps of three, and the dashed lines are the same. In Q16 the inner arrows are as in D8. A dashed arrow goes from each "
       "outer point to the inner point beside it, and another one from there through the middle to the opposite outer point.")


def graph(c, g):
    for a in ELEMS:
        c.path(between(at(a), at(mul(g, a, (1, 0)))), color="ink", width=0.8, arrow="->")
        b = mul(g, a, (0, 1))
        if mul(g, b, (0, 1)) != a:
            c.path(between(at(a), at(b), 0.3 if a[1] else 0), color="muted" if a[1] else "accent", width=0.7, dash="dashed", arrow="->")
        elif not a[1]:
            c.path(between(at(a), at(b)), color="accent", width=0.9, dash="dashed")
    for a in ELEMS:
        c.circle(at(a), D * 0.72, color="ink", width=0.6, fill=tint("accent", 0.5) if a[1] else "white")
    for i, name in enumerate(["1", "r"] + [f"r^{k}" for k in range(2, 8)]):
        t = 90 - 45 * i
        c.label(tuple(1.21 * x for x in at((i, 0))), name, pos="center", size="scriptsize")
    c.caption = f"${g}$"


@figure("a15-pgrp-cyclic", size=(FULL, 2.15), panels=3, alt=ALT)
def cyclic(a, b, d):
    for c, g in zip((a, b, d), GROUPS):
        graph(c, g)
