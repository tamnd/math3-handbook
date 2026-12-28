"""A15, Chapter 8, fig:pslq-opening. The Fano plane of F_2^3, and the projective line over F_7 with x -> x + 1 and x -> -1/x."""

from itertools import combinations, product
from math import cos, pi, sin

from mhb.figlib import FULL, figure

VEC = [v for v in product((0, 1), repeat=3) if any(v)]


def add(u, v):
    return tuple((a + b) % 2 for a, b in zip(u, v))


LINES = [set(t) for t in combinations(VEC, 3) if add(t[0], t[1]) == t[2]]
E1, E2, E3 = (1, 0, 0), (0, 1, 0), (0, 0, 1)
ROUND = {add(E1, E2), add(E1, E3), add(E2, E3)}
PAIRS = {frozenset((x, -pow(x, -1, 7) % 7)) for x in range(1, 7)}
assert len(LINES) == 7 and ROUND in LINES and PAIRS == {frozenset(t) for t in ((1, 6), (2, 3), (4, 5))}
ALT = ("Left: a triangle with the corners 100 at the lower left, 010 at the lower right and 001 on top, the middle points 110, 101 and 011 of its sides, the center 111, "
       "three segments through the center and a circle through the middle points. Right: the numbers 0 to 6 on a circle and the sign for infinity in the center. "
       "Seven curved arrows lead from each number to the next one, and from 6 to 0. Dashed lines join infinity and 0, 1 and 6, 2 and 3, 4 and 5.")


def bow(p, q, h, n=24):
    """A flat arc from p to q that bends to the right by h."""
    d = (q[0] - p[0], q[1] - p[1])
    s = (d[0] ** 2 + d[1] ** 2) ** 0.5
    m = (d[1] / s, -d[0] / s)
    return [(p[0] + t * d[0] + 4 * h * t * (1 - t) * m[0], p[1] + t * d[1] + 4 * h * t * (1 - t) * m[1]) for t in (0.17 + 0.66 * k / n for k in range(n + 1))]


@figure("a15-pslq-opening", size=(FULL, 2.5), alt=ALT)
def opening(c):
    pos = {E3: (0, 2.0)}
    pos[E1], pos[E2] = [(2.0 * cos(t), 2.0 * sin(t)) for t in (7 * pi / 6, 11 * pi / 6)]
    for u, v in combinations((E1, E2, E3), 2):
        pos[add(u, v)] = tuple((a + b) / 2 for a, b in zip(pos[u], pos[v]))
    pos[(1, 1, 1)] = (0, 0)
    for L in LINES:
        pts = [pos[v] for v in L]
        if L == ROUND:
            assert all(abs(p[0] ** 2 + p[1] ** 2 - 1) < 1e-9 for p in pts)
            c.circle((0, 0), 1.0, color="accent", width=0.9)
        else:
            c.segment(*max(combinations(pts, 2), key=lambda t: (t[0][0] - t[1][0]) ** 2 + (t[0][1] - t[1][1]) ** 2), color="accent", width=0.9)
    side = {E1: "below left", E2: "below right", E3: "above", (1, 1, 0): "below", (1, 0, 1): "above left", (0, 1, 1): "above right", (1, 1, 1): "right"}
    for v, p in pos.items():
        c.point(p, r=2.6)
        c.label(p, "".join(map(str, v)), pos=side[v], size="scriptsize", gap=8.0 if v == (1, 1, 1) else 3.0)
    x0, y0, rad = 6.6, 0.5, 1.6
    at = {x: (x0 + rad * cos(pi / 2 - 2 * pi * x / 7), y0 + rad * sin(pi / 2 - 2 * pi * x / 7)) for x in range(7)}
    at["oo"] = (x0, y0)
    for p in PAIRS | {frozenset(("oo", 0))}:
        u, v = p
        c.segment(at[u], at[v], color="ink", width=0.9, dash="dashed")
    for x in range(7):
        c.path(bow(at[x], at[(x + 1) % 7], -0.36), color="accent", width=1.0, arrow="->")
    for x, p in at.items():
        c.circle(p, 0.23, color="ink", width=0.8, fill="white", layer=3)
        c.label(p, r"\infty" if x == "oo" else str(x), pos="center", size="small")
