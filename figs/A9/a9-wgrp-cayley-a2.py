"""A9, Chapter 8, fig:wgrp-cayley-a2. The graph of W(A_2): six elements, and an edge from w to w s_i for i = 1, 2.

The program represents the elements by permutations, finds the six edges, and puts w at the middle line of the chamber
w(C). The picture is a hexagon with edges of the two kinds in turn.
"""

import math

from mhb.figlib import figure

S3 = math.sqrt(3)


def dot(u, v):
    return u[0] * v[0] + u[1] * v[1]


def reflect(v, a):
    """s_a(v) = v - 2(v, a)/(a, a) a."""
    c = 2 * dot(v, a) / dot(a, a)
    return (v[0] - c * a[0], v[1] - c * a[1])


def act(word, v):
    """The image of v under the product of the simple reflections in the word. The last letter acts first."""
    for i in reversed(word):
        v = reflect(v, SIMPLE[i - 1])
    return v


def polar(r, degrees):
    return (r * math.cos(math.radians(degrees)), r * math.sin(math.radians(degrees)))


def angle(v):
    return math.degrees(math.atan2(v[1], v[0])) % 360


def near(v, w):
    return math.dist(v, w) < 1e-9


SIMPLE = [(1.0, 0.0), (-0.5, S3 / 2)]
WORDS = [(), (1,), (2,), (1, 2), (2, 1), (1, 2, 1)]
V = polar(1, 60)


def perm(w):
    """The permutation of 1, 2, 3 of a word, as (w(1), w(2), w(3))."""
    p = [1, 2, 3]
    for i in reversed(w):
        p = [{i: i + 1, i + 1: i}.get(x, x) for x in p]
    return tuple(p)


BY = {perm(w): w for w in WORDS}
EDGES = [(w, BY[perm(w + (i,))], i) for w in WORDS for i in (1, 2) if perm(w) < perm(w + (i,))]
AT = {w: round(angle(act(w, V))) for w in WORDS}
assert len(BY) == 6 and sorted(AT.values()) == [0, 60, 120, 180, 240, 300]
assert len(EDGES) == 6 and all((AT[p] - AT[q]) % 360 in (60, 300) for p, q, _ in EDGES)

ALT = ("A hexagon whose corners are the six elements of W(A_2). Counterclockwise from the upper right corner they are e, "
       "s_1, s_1 s_2, s_1 s_2 s_1, s_2 s_1, s_2. The sides are in turn thick solid sides, for s_1, and thin dashed "
       "sides, for s_2. The side from e to s_1 is solid and the side from e to s_2 is dashed.")


@figure("a9-wgrp-cayley-a2", size=(3.0, 2.6), alt=ALT)
def cayley_a2(c):
    R = 1.7
    c.view(-2.9, 2.9, -2.2, 2.2)
    for p, q, i in EDGES:
        P, Q = polar(R, AT[p]), polar(R, AT[q])
        c.segment(P, Q, color="accent" if i == 1 else "ink", width=1.6 if i == 1 else 0.9,
                  dash="solid" if i == 1 else "dashed")
        m = ((P[0] + Q[0]) / 2, (P[1] + Q[1]) / 2)
        c.label(m, rf"s_{i}", pos=angle(m) + 180, color="accent" if i == 1 else "ink", size="small", gap=4)
    for w, d in AT.items():
        c.point(polar(R, d), " ".join(f"s_{i}" for i in w) or "e", pos=d, r=2.2, gap=5)
