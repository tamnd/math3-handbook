"""A5, Chapter 9, fig:quin-s5-transitive. The five transitive subgroups of S_5 up to conjugacy.

With the points 0..4 read as Z/5: C_5 = <k -> k + 1>, D_5 = <C_5, k -> -k>, F_20 = <C_5, k -> 2k>, A_5 and S_5.
The program builds each group by closure, checks the orders 5, 10, 20, 60, 120, transitivity, the inclusions drawn
as edges with their indices, that D_5 lies in A_5 and F_20 does not, and which groups are solvable (derived series
reaching 1). Beside each group: its order and the degree |G|/5 = [L : Q(alpha)].
"""

import itertools

from mhb.figlib import figure


def mul(p, q):  # p after q
    return tuple(p[q[i]] for i in range(5))


def inv(p):
    r = [0] * 5
    for i, x in enumerate(p):
        r[x] = i
    return tuple(r)


def closure(gens):
    g = {tuple(range(5))}
    todo = list(g)
    while todo:
        x = todo.pop()
        for s in gens:
            y = mul(s, x)
            if y not in g:
                g.add(y)
                todo.append(y)
    return frozenset(g)


def derived(G):
    return closure({mul(mul(inv(a), inv(b)), mul(a, b)) for a in G for b in G})


def solvable(G):
    while len(G) > 1:
        H = derived(G)
        if H == G:
            return False
        G = H
    return True


def sign(p):
    return (-1) ** sum(1 for i in range(5) for j in range(i + 1, 5) if p[i] > p[j])


def affine(a, b):
    return tuple((a * k + b) % 5 for k in range(5))


S5 = frozenset(itertools.permutations(range(5)))
SUB = {"C5": closure([affine(1, 1)]), "D5": closure([affine(1, 1), affine(4, 0)]),
       "F20": closure([affine(1, 1), affine(2, 0)]), "A5": frozenset(p for p in S5 if sign(p) == 1), "S5": S5}
ORDER = {k: len(v) for k, v in SUB.items()}
assert ORDER == {"C5": 5, "D5": 10, "F20": 20, "A5": 60, "S5": 120}
for G in SUB.values():
    assert {g[0] for g in G} == set(range(5))  # transitive
EDGES = [("C5", "D5"), ("D5", "F20"), ("D5", "A5"), ("F20", "S5"), ("A5", "S5")]
for lo, hi in EDGES:
    assert SUB[lo] <= SUB[hi]
assert not SUB["F20"] <= SUB["A5"]
SOLV = {k for k, v in SUB.items() if solvable(v)}
assert SOLV == {"C5", "D5", "F20"}

NAMES = {"C5": r"C_5", "D5": r"D_5", "F20": r"F_{20}", "A5": r"A_5", "S5": r"S_5"}
POS = {"C5": (0, 0), "D5": (0, 1), "F20": (-0.9, 2), "A5": (0.9, 2.6), "S5": (0, 3.6)}
ALT = ("A lattice of five groups ordered by inclusion, with S 5 at the top and C 5 at the bottom. C 5 lies under D 5 "
       "with index 2. D 5 lies under F 20 with index 2 and under A 5 with index 6. F 20 lies under S 5 with index 6, "
       "and A 5 under S 5 with index 2. Beside each group are its order and the degree of the splitting field over "
       "the field of one root: 5 and 1, 10 and 2, 20 and 4, 60 and 12, 120 and 24. C 5, D 5 and F 20, the "
       "solvable groups, sit on shaded boxes.")


@figure("a5-quin-s5-transitive", size=(4.4, 2.9), alt=ALT)
def transitive(c):
    for k in sorted(SOLV):
        x, y = POS[k]
        c.region([(x - 0.3, y - 0.22), (x + 0.3, y - 0.22), (x + 0.3, y + 0.22), (x - 0.3, y + 0.22)], color="accent")
    for lo, hi in EDGES:
        (a, b), (p, q) = POS[hi], POS[lo]
        c.segment((a, b - 0.2), (p, q + 0.2), color="muted", width=0.6)
        c.label(((a + p) / 2, (b + q) / 2), str(ORDER[hi] // ORDER[lo]), pos="center", size="scriptsize",
                color="muted", halo=True)
    for k, (x, y) in POS.items():
        c.label((x, y), NAMES[k], pos="center", color="accent" if k in SOLV else "ink")
        side = "left" if k == "F20" else "right"
        c.label((x, y), str(ORDER[k]) + r",\ " + str(ORDER[k] // 5), pos=side, size="scriptsize", color="muted",
                gap=12)
    c.label((1.7, 0.2), r"\lvert G\rvert,\ [L : \mathbb{Q}(\alpha)]", pos="left", size="scriptsize", color="muted")
