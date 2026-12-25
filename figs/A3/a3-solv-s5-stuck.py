"""A3, Chapter 10, fig:solv-s5-stuck. The derived series of S_5 stops at A_5.

The program computes S_5' and then (S_5')' by commutators on permutations of 0..4. It checks the orders 120, 60
and 60: the series stops at A_5 and never reaches the trivial group.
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


G = set(permutations(range(5)))
D1 = derived(G, 5)
D2 = derived(D1, 5)
ORD = [len(G), len(D1), len(D2)]
assert ORD == [120, 60, 60]
assert D1 == D2

ALT = ("Three bars of heights 120, 60 and 60 for S_5, its derived subgroup A_5 and the derived subgroup of A_5, "
       "which is A_5 again. An arrow marked same leads to the last bar, and a note says that the series is stuck and "
       "never reaches the trivial group.")

NAME = [r"S_5", r"S_5' = A_5", r"A_5' = A_5"]
COL = ["series1", "series2", "series2"]


@figure("a3-solv-s5-stuck", size=(FULL, 2.8), alt=ALT)
def bars(c):
    s = 0.018
    for i, n in enumerate(ORD):
        x = 2.0 * i
        c.region([(x, 0), (x + 1.0, 0), (x + 1.0, n * s), (x, n * s)], color=COL[i], k=0.3, edge="ink", width=0.5)
        c.label((x + 0.5, n * s), str(n), pos="above", size="footnotesize")
        c.label((x + 0.5, 0), NAME[i], pos="below", size="footnotesize")
    c.arrow((1.05, 0.6), (1.95, 0.6), color="muted", label=r"\mathbb{Z}/2")
    c.arrow((3.05, 0.6), (3.95, 0.6), color="muted", label=r"\text{same}")
    c.label((5.4, 0.55), r"\text{stuck: never } \{e\}", pos="right", size="footnotesize", color="series5")
    c.segment((-0.2, 0), (6.9, 0), color="ink", width=0.5)
