"""A3, Chapter 10, fig:solv-opening. S_4 peeled into layers with abelian quotients.

The program builds S_4 as permutations of 0..3 and computes its derived series by commutators: S_4' = A_4,
A_4' = V and V' = {e}. It checks the orders 24, 12, 4, 1 and that each quotient is abelian. The elements are drawn
as dots on rings: the identity in the middle, then the 3 other elements of V, then the 8 elements of A_4 outside V
(the 3-cycles), then the 12 odd permutations.
"""

import math
from itertools import permutations

from mhb.figlib import FULL, figure


def mul(p, q):                      # first q, then p
    return tuple(p[q[i]] for i in range(4))


def inv(p):
    r = [0] * 4
    for i, x in enumerate(p):
        r[x] = i
    return tuple(r)


def comm(a, b):
    return mul(mul(a, b), mul(inv(a), inv(b)))


E = (0, 1, 2, 3)


def closure(gens):
    s, todo = {E}, [E]
    while todo:
        x = todo.pop()
        for g in gens:
            y = mul(x, g)
            if y not in s:
                s.add(y)
                todo.append(y)
    return s


def derived(h):
    return closure({comm(a, b) for a in h for b in h})


S4 = set(permutations(range(4)))
SERIES = [S4]
while len(SERIES[-1]) > 1:
    SERIES.append(derived(SERIES[-1]))
assert [len(h) for h in SERIES] == [24, 12, 4, 1]
# each quotient is abelian: every commutator of the bigger group lies in the smaller one
assert all(all(comm(a, b) in SERIES[i + 1] for a in SERIES[i] for b in SERIES[i]) for i in range(3))
RINGS = [len(SERIES[i]) - len(SERIES[i + 1]) for i in range(3)]
assert RINGS == [12, 8, 3]

ALT = ("Three nested discs around a centre dot. The centre dot is the identity. The innermost disc holds V, with 3 "
       "more dots. The middle disc holds A_4, with 8 more dots, and the outer disc holds S_4, with 12 more dots. "
       "Labels on the right give the quotients S_4/A_4 = Z/2, A_4/V = Z/3 and V/{e} = V, all abelian.")

R = [1.75, 1.2, 0.62]
DOT = [1.48, 0.92, 0.36]
COL = ["series1", "series2", "series3"]
NAME = [r"S_4", r"A_4", r"V"]
QUO = [r"S_4/A_4 \cong \mathbb{Z}/2", r"A_4/V \cong \mathbb{Z}/3", r"V/\{e\} = V"]


def disc(r, n=96):
    return [(r * math.cos(2 * math.pi * k / n), r * math.sin(2 * math.pi * k / n)) for k in range(n)]


@figure("a3-solv-opening", size=(FULL, 3.4), alt=ALT)
def opening(c):
    for i in range(3):
        c.region(disc(R[i]), color=COL[i], k=0.55 + 0.1 * i, edge="ink", width=0.5)
    for i in range(3):
        n = RINGS[i]
        for k in range(n):
            a = 2 * math.pi * (k + 0.5) / n + math.pi / 2
            c.point((DOT[i] * math.cos(a), DOT[i] * math.sin(a)), color="ink", r=1.5)
        c.label((-R[i] * 0.72, R[i] * 0.72), NAME[i], pos="above left", size="footnotesize")
    c.point((0, 0), color="ink", r=1.8)
    c.label((0, 0), "e", pos="below", size="scriptsize", gap=2.5)
    for i in range(3):
        y = 1.0 - 0.95 * i
        x0 = (R[i] + (R[i + 1] if i < 2 else 0.0)) / 2
        c.segment((x0, y * 0.35), (2.35, y), color="muted", width=0.4)
        c.label((2.35, y), QUO[i], pos="right", size="footnotesize", color=COL[i])
