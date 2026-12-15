"""A3, Chapter 10, fig:solv-derived-s4. The derived series of S_4 as bars of orders.

The program computes the derived series of S_4 by commutators and checks the orders 24, 12, 4, 1. Each bar has a
height proportional to the order, and each gap carries the quotient between the two terms.
"""

from itertools import permutations

from mhb.figlib import FULL, figure


def mul(p, q):
    return tuple(p[q[i]] for i in range(len(q)))


def inv(p):
    r = [0] * len(p)
    for i, x in enumerate(p):
        r[x] = i
    return tuple(r)


def closure(gens, n):
    e = tuple(range(n))
    s, todo = {e}, [e]
    while todo:
        x = todo.pop()
        for g in gens:
            y = mul(x, g)
            if y not in s:
                s.add(y)
                todo.append(y)
    return s


def derived(h, n):
    return closure({mul(mul(a, b), mul(inv(a), inv(b))) for a in h for b in h}, n)


G = set(permutations(range(4)))
ORD = [len(G)]
h = G
while len(h) > 1:
    h = derived(h, 4)
    ORD.append(len(h))
assert ORD == [24, 12, 4, 1]

ALT = ("Four bars of heights 24, 12, 4 and 1 for S_4, A_4, V and the trivial group. Between the bars are the "
       "quotients Z/2, Z/3 and the Klein group V, each abelian. The last bar has order 1, so S_4 is solvable.")

NAME = [r"S_4", r"A_4", r"V", r"\{e\}"]
QUO = [r"\mathbb{Z}/2", r"\mathbb{Z}/3", r"V"]
COL = ["series1", "series2", "series3", "series4"]


@figure("a3-solv-derived-s4", size=(FULL, 2.8), alt=ALT)
def bars(c):
    s = 0.09
    for i, n in enumerate(ORD):
        x = 1.6 * i
        c.region([(x, 0), (x + 0.8, 0), (x + 0.8, n * s), (x, n * s)], color=COL[i], k=0.3, edge="ink", width=0.5)
        c.label((x + 0.4, n * s), str(n), pos="above", size="footnotesize")
        c.label((x + 0.4, 0), NAME[i], pos="below", size="footnotesize")
    for i in range(3):
        x = 1.6 * i + 0.8
        y = ORD[i + 1] * s + 0.25
        c.arrow((x + 0.05, y), (x + 0.75, y), color="muted")
        c.label((x + 0.4, y), QUO[i], pos="above", size="scriptsize")
    c.segment((-0.2, 0), (5.8, 0), color="ink", width=0.5)
