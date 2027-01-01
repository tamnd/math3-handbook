"""D15, Chapter 11, fig:canp-near-perfect. A perfect and a near-perfect matching of the cycle C_6.

The program lists all matchings of C_6 and checks that it has 2 perfect matchings (3 edges) and 9 near-perfect
matchings (2 edges), so q = 9/2, as def:canp-near-perfect and ex:canp-broder-small say. It checks that the drawn
matchings {01, 23, 45} and {01, 34} are of these kinds, and that the holes of the second are the vertices 2 and 5,
drawn as u and v.
"""

import itertools
import math
from fractions import Fraction

from mhb.figlib import FULL, figure, style

N = 6
EDGES = [(v, (v + 1) % N) for v in range(N)]


def is_matching(m):
    vs = [v for x in m for v in x]
    return len(vs) == len(set(vs))


BY_SIZE = {k: [set(s) for s in itertools.combinations(EDGES, k) if is_matching(s)] for k in range(4)}
assert len(BY_SIZE[3]) == 2 and len(BY_SIZE[2]) == 9
assert Fraction(len(BY_SIZE[2]), len(BY_SIZE[3])) == Fraction(9, 2)
PERFECT = {(0, 1), (2, 3), (4, 5)}
NEAR = {(0, 1), (3, 4)}
assert PERFECT in BY_SIZE[3] and NEAR in BY_SIZE[2]
HOLES = sorted(set(range(N)) - {v for x in NEAR for v in x})
assert HOLES == [2, 5]

R = 0.8


def pos(ox, v):
    a = math.pi / 2 - 2 * math.pi * v / N
    return (ox + R * math.cos(a), R * math.sin(a))


ALT = ("Two copies of the cycle with six vertices. In each copy the edges of the matching are thick and coloured "
       "and the other edges are thin and grey. Left: three thick edges, every second edge of the cycle, so every "
       "vertex is covered. Right: two thick edges, and two opposite vertices, one at the lower right and one at the "
       "upper left, are not covered; they are drawn as open circles and labelled u and v.")


@figure("d15-canp-near-perfect", size=(0.9 * FULL, 2.2), alt=ALT)
def draw(c):
    for k, m in enumerate([PERFECT, NEAR]):
        ox = 3.2 * k
        for u, v in EDGES:
            inm = (u, v) in m
            c.segment(pos(ox, u), pos(ox, v), color="accent" if inm else "muted",
                      width=style.CURVE * 1.6 if inm else style.CTRL)
        for v in range(N):
            hole = k == 1 and v in HOLES
            c.point(pos(ox, v), r=2.4 if hole else 2.0, hollow=hole)
        if k == 1:
            c.label(pos(ox, 2), "u", pos=-30, size="footnotesize", gap=5.0)
            c.label(pos(ox, 5), "v", pos=150, size="footnotesize", gap=5.0)
