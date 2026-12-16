"""F3, Chapter 4, fig:tfr-well-founded. A well-founded relation R on six points a, ..., f, drawn with an arrow from y
to x when y R x, and each point at the height of its rank: a and b have no predecessors and rank 0, c and d have rank
1, e has rank 2, f has rank 3.

The program computes the ranks by the recursion rk(x) = sup {rk(y) + 1 : y R x}, and checks that each rank is the
length of the longest descending chain from the point.
"""

from functools import cache

from mhb.figlib import FULL, figure, tint

PRED = {"a": [], "b": [], "c": ["a", "b"], "d": ["a"], "e": ["c", "d"], "f": ["b", "e"]}


@cache
def rank(x):
    return max((rank(y) + 1 for y in PRED[x]), default=0)


@cache
def chain(x):
    return max((1 + chain(y) for y in PRED[x]), default=0)


RANK = {x: rank(x) for x in PRED}
assert RANK == {"a": 0, "b": 0, "c": 1, "d": 1, "e": 2, "f": 3}
assert all(RANK[x] == chain(x) for x in PRED)

P = {"a": (0.0, 0.0), "b": (2.0, 0.0), "c": (0.5, 1.0), "d": (-0.7, 1.0), "e": (0.0, 2.0), "f": (1.4, 3.0)}
assert all(P[x][1] == RANK[x] for x in PRED)

ALT = ("Six points on four levels, with the levels marked rank 0 to rank 3 on the left. On rank 0 are a and b. On "
       "rank 1 are d, with an arrow from a, and c, with arrows from a and b. On rank 2 is e, with arrows from c and d. "
       "On rank 3 is f, with arrows from b and e. All arrows point up. The longest chain f, e, c, a is drawn in the "
       "accent colour.")

LONG = [("a", "c"), ("c", "e"), ("e", "f")]


@figure("f3-tfr-well-founded", size=(FULL * 0.6, 2.1), alt=ALT)
def well_founded(c):
    for r in range(4):
        c.path([(-1.2, r), (2.4, r)], color="light", width=0.4)
        c.label((-1.3, r), rf"\text{{rank }} {r}", pos="left", size="small")
    for x, ys in PRED.items():
        for y in ys:
            accent = (y, x) in LONG
            p, q = P[y], P[x]
            d = ((q[0] - p[0]), (q[1] - p[1]))
            n = (d[0] ** 2 + d[1] ** 2) ** 0.5
            u = (d[0] / n * 0.12, d[1] / n * 0.12)
            c.arrow((p[0] + u[0], p[1] + u[1]), (q[0] - u[0], q[1] - u[1]), width=0.6,
                    color="accent" if accent else "ink")
    for x, p in P.items():
        c.point(p, x, pos="right", color="accent" if x in "acef" else "ink")
