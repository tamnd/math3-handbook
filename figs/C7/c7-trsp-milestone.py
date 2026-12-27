"""C7, Chapter 12, fig:trsp-milestone. The point x of the prism, 5x/6 as a mixture of trees, and x/2 on the cuts.

The program checks with exact fractions that x satisfies all degree equations and cuts, that the six edge sets are
spanning trees, that their weights have the sum 1 and give 5x/6 on each edge, and that x/2 is at least 1 on each cut."""

from collections import Counter
from fractions import Fraction as Q
from itertools import combinations
from math import atan2, cos, pi, sin

from mhb.figlib import FULL, figure

LONG, SHORT = [(0, 3), (1, 4), (2, 5)], [(0, 1), (0, 2), (1, 2), (3, 4), (3, 5), (4, 5)]
X = {e: Q(1) for e in LONG} | {e: Q(1, 2) for e in SHORT}
cut = lambda U: sum(x for (u, v), x in X.items() if (u in U) != (v in U))
SETS = [set(U) for k in range(1, 6) for U in combinations(range(6), k)]
assert all(cut({v}) == 2 for v in range(6)) and min(cut(U) for U in SETS) == 2 and sum(X.values()) == 6
MIX = [([(0, 2), (1, 2), (4, 5), (3, 5), (0, 3)], 2), ([(3, 4), (0, 2), (4, 5), (1, 4), (2, 5)], 2),
       ([*LONG, (0, 1), (3, 5)], 3), ([*LONG, (3, 4), (1, 2)], 3), ([*LONG, (0, 1), (0, 2)], 1),
       ([*LONG, (0, 1), (4, 5)], 1)]


def tree(T):
    seen = {0}
    for _ in range(6):
        seen |= {w for e in T if set(e) & seen for w in e}
    return len(T) == 5 and len(seen) == 6


total = Counter()
for T, w in MIX:
    assert tree(T) and all(e in X for e in T)
    for e in T:
        total[e] += Q(w, 12)
assert sum(w for _, w in MIX) == 12 and all(total[e] == Q(5, 6) * x for e, x in X.items())
assert [i for i, (T, _) in enumerate(MIX) if (0, 3) not in T] == [1]
ODD = [v for v in range(6) if sum(v in e for e in MIX[1][0]) % 2]
assert ODD == [0, 1, 3, 4]
U = {3, 5}
assert len(U & set(ODD)) == 1 and cut(U) / 2 == Q(3, 2) and min(cut(S) for S in SETS) / 2 == 1

ALT = ("Three parts. (a) The prism: an outer triangle 0, 1, 2 and an inner triangle 3, 4, 5. The edges 03, 14, 25 are "
       "thick with the value 1, and the six edges of the triangles are thin with the value 1/2. (b) Six small prisms, each "
       "with a thick spanning tree and its weight: 2/12, 2/12, 3/12, 3/12, 1/12, 1/12. The second tree has the edges 34, "
       "02, 45, 14, 25. (c) The prism with 1/2 on the edges 03, 14, 25 and 1/4 on the triangles. The vertices 0, 1, 3, "
       "4 are squares, and a dashed curve surrounds the vertices 3 and 5.")
UNIT = {v: ((1.0 if v < 3 else 0.42) * cos(a), (1.0 if v < 3 else 0.42) * sin(a))
        for v, a in ((v, pi / 2 + 2 * pi * (v % 3) / 3) for v in range(6))}
OUT = {0: "above", 1: "below", 2: "below"}


def spot(v, o, s):
    return o[0] + s * UNIT[v][0], o[1] + s * UNIT[v][1]


@figure("c7-trsp-milestone", size=(FULL, 2.5), alt=ALT)
def milestone(c):
    left, right, s = (0.0, 0.0), (10.4, 0.0), 1.75
    for o, names, half in ((left, {1: "1", 0.5: r"\tfrac12"}, False), (right, {1: r"\tfrac12", 0.5: r"\tfrac14"}, True)):
        for (u, v), x in X.items():
            p, q = spot(u, o, s), spot(v, o, s)
            c.segment(p, q, color="accent" if x == 1 else "ink", width=2.0 if x == 1 else 0.7)
            c.label(((p[0] + q[0]) / 2, (p[1] + q[1]) / 2), names[float(x)], pos="center", size="tiny", halo=True)
        for v in range(6):
            x, y = spot(v, o, s)
            if half and v in ODD:
                h = 0.085
                c.polygon([(x - h, y - h), (x + h, y - h), (x + h, y + h), (x - h, y + h)], fill="ink", width=0.4)
                else:
                c.point((x, y), r=1.9)
            if v < 3:
                c.label((x, y), str(v), pos=OUT[v], size="scriptsize", gap=3.6)
            else:  # the name of an inner vertex stands inside the small triangle
                t = 1 - 0.31 / (0.42 * s)
                c.label((o[0] + t * (x - o[0]), o[1] + t * (y - o[1])), str(v), pos="center", size="scriptsize")
    p, q = spot(3, right, s), spot(5, right, s)
    a, r = atan2(q[1] - p[1], q[0] - p[0]), 0.36
    ring = [(q[0] + r * cos(a - pi / 2 + pi * k / 16), q[1] + r * sin(a - pi / 2 + pi * k / 16)) for k in range(17)]
    ring += [(p[0] + r * cos(a + pi / 2 + pi * k / 16), p[1] + r * sin(a + pi / 2 + pi * k / 16)) for k in range(17)]
    c.path([*ring, ring[0]], color="ink", width=1.1, dash="dashed")
    for i, (T, w) in enumerate(MIX):
        o = (3.3 + 1.9 * (i % 3), 1.25 - 2.15 * (i // 3))
        for e in X:
            on = e in T
            c.segment(spot(e[0], o, 0.72), spot(e[1], o, 0.72), color="accent" if on else "light",
                      width=1.4 if on else 0.5)
        for v in range(6):
            c.point(spot(v, o, 0.72), r=1.1)
        c.label((o[0], o[1] - 0.68), f"{w}/12", pos="center", size="scriptsize")
    for x, name in ((0.0, "(a)"), (5.2, "(b)"), (10.4, "(c)")):
        c.text((x, -2.05), name, size="footnotesize")
