"""C7, Chapter 10, fig:lpro-halves. A solution of the vertex cover program with the values 0, 1/2, 1, and the rest.

The program checks that the solution is feasible with the value 7/2, that a dual solution has the same value, and that
s, a, c, d is a cover while no three vertices are one."""

import math
from fractions import Fraction as Q
from itertools import combinations

from mhb.figlib import FULL, figure

EDGE = ["ab", "bc", "cd", "de", "ae", "as", "bs", "ps", "qs"]
HALF = Q(1, 2)
X = {**dict.fromkeys("abcde", HALF), "s": Q(1), "p": Q(0), "q": Q(0)}
Y = {**dict.fromkeys(["ab", "bc", "cd", "de", "ae"], HALF), "ps": Q(1), "as": Q(0), "bs": Q(0), "qs": Q(0)}
assert all(X[e[0]] + X[e[1]] >= 1 for e in EDGE)
assert all(sum(y for e, y in Y.items() if v in e) <= 1 for v in X)
assert sum(X.values()) == sum(Y.values()) == Q(7, 2)
covers = lambda S, E=EDGE: all(set(e) & set(S) for e in E)
CORE = EDGE[:5]
assert covers("sacd") and not any(covers(S) for S in combinations(X, 3))
assert covers("acd", CORE) and not any(covers(S, CORE) for S in combinations("abcde", 2))

P = {v: (1.3 * math.cos(math.radians(t)), 1.3 * math.sin(math.radians(t)))
     for v, t in zip("abcde", (36, -36, -108, 180, 108))}
P |= {"s": (2.7, 0), "p": (4.0, 0.9), "q": (4.0, -0.9)}
POS = {"a": "above", "b": "below", "c": "below", "d": "left", "e": "above", "s": "above", "p": "right", "q": "right"}
R = 0.17

ALT = ("(a) A cycle with the vertices a, b, c, d, e, each drawn as a circle whose left half is filled. A filled vertex s "
       "is joined to a, b, p and q, and p and q are empty circles. (b) The cycle a, b, c, d, e alone. The vertices a, c "
       "and d are filled, and b and e are empty.")


def draw(c, edges, part):
    for e in edges:
        c.segment(P[e[0]], P[e[1]], color="muted", width=0.9)
    for v in sorted(set("".join(edges))):
        x, y = P[v]
        c.circle((x, y), R, color="ink", width=0.8, fill="accent" if part[v] == 1 else "white")
        if part[v] == HALF:
            turn = [math.radians(90 + 6 * k) for k in range(31)]
            c.polygon([(x + R * math.cos(t), y + R * math.sin(t)) for t in turn], fill="accent", width=0.5)
        c.label((x, y), rf"\mathrm{{{v}}}", pos=POS[v], gap=8)


@figure("c7-lpro-halves", size=(FULL, 1.8), panels=2, ratios=(1.75, 1.0), alt=ALT)
def halves(a, b):
    draw(a, EDGE, X)
    a.caption = "value 7/2"
    draw(b, CORE, {v: Q(v in "acd") for v in "abcde"})
    b.caption = "the part with halves"
