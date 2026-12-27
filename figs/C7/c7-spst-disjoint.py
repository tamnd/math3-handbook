"""C7, Chapter 3, fig:spst-disjoint. Two arborescences without a common arc, and the sets that exactly two arcs enter.

The digraph has the root r, the vertices 1, 2, 3 and six arcs. The program counts the arcs that enter each of the seven
nonempty sets without r, and it checks that both sets of arcs are arborescences and that they use each arc once."""

import math
from itertools import combinations

from mhb.figlib import FULL, figure

ARCS = ["r1", "r2", "12", "21", "13", "23"]
FIRST, SECOND = ["r1", "12", "13"], ["r2", "21", "23"]
assert sorted(FIRST + SECOND) == sorted(ARCS)
for tree in (FIRST, SECOND):
    seen = {"r"}
    for _ in range(3):
        seen |= {a[1] for a in tree if a[0] in seen}
    assert seen == set("r123") and sorted(a[1] for a in tree) == ["1", "2", "3"]
ENTER = {"".join(s): sum(a[0] not in s and a[1] in s for a in ARCS) for k in (1, 2, 3) for s in combinations("123", k)}
assert ENTER == {"1": 2, "2": 2, "3": 2, "12": 2, "13": 3, "23": 3, "123": 2}

ALT = ("Two drawings of a digraph with r at the left, 1 above, 2 below and 3 at the right. (a) The arcs r to 1, 1 to 2 and 1 "
       "to 3 are solid, and the arcs r to 2, 2 to 1 and 2 to 3 are dashed. (b) All arcs are thin. Closed curves go around "
       "1, around 2, around 3, around 1 and 2 together, and around 1, 2 and 3 together.")
POS = {"r": (0, 0), "1": (2, 1.1), "2": (2, -1.1), "3": (4, 0)}
R = 0.25


def arcs(c, style):
    for a in ARCS:
        p, q = POS[a[0]], POS[a[1]]
        d = math.dist(p, q)
        ux, uy = (q[0] - p[0]) / d, (q[1] - p[1]) / d
        s = 0.11 if a in ("12", "21") else 0
        p = (p[0] + (R + 0.03) * ux - uy * s, p[1] + (R + 0.03) * uy + ux * s)
        q = (q[0] - (R + 0.03) * ux - uy * s, q[1] - (R + 0.03) * uy + ux * s)
        c.arrow(p, q, **style(a))
    for v, p in POS.items():
        c.circle(p, R, color="ink", fill="white", width=0.7)
        c.label(p, v, pos="center", size="footnotesize")


def round_hull(vs, m):
    pts = sorted((POS[v][0] + m * math.cos(math.pi * k / 24), POS[v][1] + m * math.sin(math.pi * k / 24))
                 for v in vs for k in range(48))

    def half(ps):
        out = []
        for p in ps:
            while len(out) > 1 and ((out[-1][0] - out[-2][0]) * (p[1] - out[-2][1])
                                    <= (out[-1][1] - out[-2][1]) * (p[0] - out[-2][0])):
                out.pop()
            out.append(p)
        return out[:-1]
    return half(pts) + half(pts[::-1])


@figure("c7-spst-disjoint", size=(FULL, 1.95), panels=2, alt=ALT)
def disjoint(a, b):
    arcs(a, lambda x: dict(color="accent", width=1.6) if x in FIRST else dict(color="ink", width=1.2, dash="dashed"))
    a.caption = "two arborescences"
    arcs(b, lambda x: dict(color="ink", width=0.6))
    for vs, m in (("1", 0.38), ("2", 0.38), ("3", 0.38), ("12", 0.54), ("123", 0.7)):
        b.polygon(round_hull(vs, m), color="accent", width=1.0)
    b.caption = "sets with two entering arcs"
