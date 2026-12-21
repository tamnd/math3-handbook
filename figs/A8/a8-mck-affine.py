"""A8, Chapter 6, fig:mck-affine. Two elements of the affine group of Z/7 acting on the seven points.

The program checks that the translation x -> x + 1 is one 7-cycle 0 -> 1 -> ... -> 6 -> 0, and that x -> 3x fixes 0
and is the 6-cycle 1 -> 3 -> 2 -> 6 -> 4 -> 5 -> 1 on the other points, since 3 has order 6 in (Z/7)^x. It checks the
class sizes 1, 6, 7, 7, 7, 7, 7 of Aff(Z/7), found by brute force, which sum to 42.
"""

import math

from mhb.figlib import FULL, figure

P = 7
G = [(a, b) for a in range(1, P) for b in range(P)]


def mul(g, h):
    return ((g[0] * h[0]) % P, (g[0] * h[1] + g[1]) % P)


def inv(g):
    a = pow(g[0], -1, P)
    return (a, (-a * g[1]) % P)


def cycle(f, start):
    out, x = [start], f(start)
    while x != start:
        out.append(x)
        x = f(x)
    return out


assert cycle(lambda x: (x + 1) % P, 0) == list(range(P))
CYC = cycle(lambda x: (3 * x) % P, 1)
assert CYC == [1, 3, 2, 6, 4, 5] and (3 * 0) % P == 0
CLASSES = {frozenset(mul(mul(x, g), inv(x)) for x in G) for g in G}
assert sorted(len(k) for k in CLASSES) == [1, 6, 7, 7, 7, 7, 7] and len(G) == 42

ALT = ("Two panels of seven points. Left: the points 0 to 6 on a circle, with accent arrows from each point to the "
       "next, x to x + 1, one 7-cycle. Right: the point 0 at the center, unmoved, and the points 1, 3, 2, 6, 4, 5 in "
       "this order on a circle, with accent arrows x to 3x around the circle, one 6-cycle.")


def ring(c, cx, labels, r, center=None):
    n = len(labels)
    pts = [(cx + r * math.cos(math.pi / 2 - 2 * math.pi * k / n), r * math.sin(math.pi / 2 - 2 * math.pi * k / n))
           for k in range(n)]
    for k in range(n):
        p, q = pts[k], pts[(k + 1) % n]
        t = 0.14
        c.arrow((p[0] + t * (q[0] - p[0]), p[1] + t * (q[1] - p[1])),
                (q[0] - t * (q[0] - p[0]), q[1] - t * (q[1] - p[1])), color="accent", width=0.8)
    for k, p in enumerate(pts):
        c.point(p, r=2.0)
        ang = math.atan2(p[1], p[0] - cx)
        c.label((p[0] + 0.45 * math.cos(ang), p[1] + 0.45 * math.sin(ang)), str(labels[k]), pos="center",
                size="footnotesize")
    if center is not None:
        c.point((cx, 0), r=2.0)
        c.label((cx, 0), str(center), pos="below", size="footnotesize")


@figure("a8-mck-affine", size=(FULL, 2.4), alt=ALT)
def affine(c):
    r = 2.0
    ring(c, 0.0, list(range(P)), r)
    ring(c, 7.5, CYC, r, center=0)
    c.label((0.0, -r - 0.9), r"x \mapsto x + 1", pos="center", size="footnotesize")
    c.label((7.5, -r - 0.9), r"x \mapsto 3x", pos="center", size="footnotesize")
