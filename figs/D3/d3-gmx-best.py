"""D3, Chapter 10, fig:gmx-best. The complete directed graph on 1, 2, 3, an arborescence T converging to 1, and the
Euler circuit that the BEST construction gives from T and the first arc e_0 = 1 -> 2.

The method: the program counts the arborescences converging to 1 (there are 3), runs the construction (leave each
vertex v != 1 by its arc of T only when no other arc out of v is left, and leave 1 by e_0 first), checks that the
circuit is 1, 2, 3, 2, 1, 3, 1 and uses each arc once, and counts by brute force the Euler circuits that start with
e_0. There are 3 of them, which is tau_1 times the product of the (d^+(v) - 1)! = 1.
"""

import math
import os
import sys
from itertools import permutations, product

sys.path.insert(0, os.path.dirname(__file__))
from digkit import arc, dot  # noqa: E402

from mhb.figlib import figure, style  # noqa: E402

V = [1, 2, 3]
ARCS = [(u, v) for u in V for v in V if u != v]
T = [(2, 1), (3, 1)]
E0 = (1, 2)


def converges(choice):
    nxt = dict(choice)
    for v in nxt:
        seen, x = set(), v
        while x != 1:
            if x in seen:
                return False
            seen.add(x)
            x = nxt[x]
    return True


TAU = [ch for ch in product(*([a for a in ARCS if a[0] == v] for v in (2, 3))) if converges(ch)]
assert len(TAU) == 3 and tuple(T) in TAU

# The construction: at vertex v, the order of the arcs out of v. The arc of T goes last, e_0 goes first at 1.
ORDER = {}
for v in V:
    out = [a for a in ARCS if a[0] == v]
    if v == 1:
        ORDER[v] = [E0] + [a for a in out if a != E0]
    else:
        ORDER[v] = [a for a in out if a not in T] + [a for a in out if a in T]
walk, x, used = [1], 1, {v: 0 for v in V}
while used[x] < len(ORDER[x]):
    a = ORDER[x][used[x]]
    used[x] += 1
    x = a[1]
    walk.append(x)
assert walk == [1, 2, 3, 2, 1, 3, 1]
STEPS = list(zip(walk, walk[1:]))
assert sorted(STEPS) == sorted(ARCS)


def is_circuit(seq):
    return seq[0] == E0 and all(seq[i][1] == seq[i + 1][0] for i in range(len(seq) - 1)) and seq[-1][1] == 1


EC = [p for p in permutations(ARCS) if is_circuit(p)]
assert len(EC) == 3 == len(TAU) * math.factorial(1) ** 3

POS = {1: (-0.9, -0.55), 2: (0.0, 0.85), 3: (0.9, -0.55)}
BEND = 0.17
NUM = {a: i + 1 for i, a in enumerate(STEPS)}

ALT = ("Two copies of a triangle of dots 1 (bottom left), 2 (top) and 3 (bottom right), with two curved arrows "
       "between each two dots, one each way. Left: the arrows from 2 to 1 and from 3 to 1 are in one color and the "
       "arrow from 1 to 2, marked e0, is in a second color; the other arrows are grey. Right: the six arrows carry "
       "the numbers 1 to 6 in the order of the circuit 1, 2, 3, 2, 1, 3, 1.")


def mid(u, v):
    p, q = POS[u], POS[v]
    dx, dy = q[0] - p[0], q[1] - p[1]
    d = math.hypot(dx, dy)
    off = 0.14 + BEND * d / 2
    return ((p[0] + q[0]) / 2 - off * dy / d, (p[1] + q[1]) / 2 + off * dx / d)


@figure("d3-gmx-best", size=(4.0, 1.7), panels=2, alt=ALT)
def best(a, b):
    for u, v in ARCS:
        col, w = ("series1", style.CURVE) if (u, v) in T else (("series2", style.CURVE) if (u, v) == E0
                                                                 else ("muted", style.VECTOR))
        arc(a, POS[u], POS[v], color=col, width=w, gap=0.13, bend=BEND)
        if (u, v) == E0:
            a.label(mid(u, v), "e_0", pos="center", color="series2", size="small")
        arc(b, POS[u], POS[v], gap=0.13, bend=BEND)
        b.label(mid(u, v), str(NUM[(u, v)]), pos="center", size="small")
    for c in (a, b):
        for v, p in POS.items():
            dot(c, p, label=str(v), pos={1: "below left", 2: "above", 3: "below right"}[v])
