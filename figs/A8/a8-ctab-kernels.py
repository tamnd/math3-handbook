"""A8, Chapter 4, fig:ctab-kernels. The normal subgroups of S_4 read from the kernels of its characters.

The program lists S_4, finds its normal subgroups by brute force as the unions of classes that are closed under
products, and gets 1 < V_4 < A_4 < S_4. It computes the kernel {g : chi(g) = chi(1)} of each irreducible character
from the table, checks that the kernels are S_4, A_4, V_4, 1, 1, and checks that every normal subgroup is an
intersection of kernels.
"""

import itertools

from mhb.figlib import FULL, figure

PERMS = list(itertools.permutations(range(4)))


def mul(p, q):
    return tuple(p[q[i]] for i in range(4))


def cycle_type(p):
    seen, t = set(), []
    for i in range(4):
        n, j = 0, i
        while j not in seen:
            seen.add(j)
            j, n = p[j], n + 1
        if n:
            t.append(n)
    return tuple(sorted(t, reverse=True))


TYPES = [(1, 1, 1, 1), (2, 1, 1), (2, 2), (3, 1), (4,)]
CLASSES = [frozenset(p for p in PERMS if cycle_type(p) == t) for t in TYPES]
TABLE = [[1, 1, 1, 1, 1], [1, -1, 1, 1, -1], [2, 0, 2, -1, 0], [3, 1, -1, 0, -1], [3, -1, -1, 0, 1]]
NORMAL = []
for r in range(1, 6):
    for cs in itertools.combinations(range(5), r):
        if 0 not in cs:
            continue
        H = frozenset().union(*(CLASSES[k] for k in cs))
        if all(mul(a, b) in H for a in H for b in H):
            NORMAL.append(cs)
assert NORMAL == [(0,), (0, 2), (0, 2, 3), (0, 1, 2, 3, 4)]
KERNELS = [tuple(k for k in range(5) if row[k] == row[0]) for row in TABLE]
assert KERNELS == [(0, 1, 2, 3, 4), (0, 2, 3), (0, 2), (0,), (0,)]
for cs in NORMAL:
    inter = set(range(5))
    for K in KERNELS:
        if set(cs) <= set(K):
            inter &= set(K)
    assert inter == set(cs)
ORDERS = [sum(len(CLASSES[k]) for k in cs) for cs in NORMAL]
assert ORDERS == [1, 4, 12, 24]

ALT = ("Left: a vertical chain of four dots, the normal subgroups of S 4: 1 of order 1 at the bottom, then V 4 of "
       "order 4, A 4 of order 12 and S 4 of order 24 at the top. Right: the five characters, each with the classes "
       "where it takes the value chi of 1, and an arrow to its kernel: 1 to S 4, sgn to A 4, chi 2 to V 4, and chi "
       "3 and chi 3 prime to 1.")

NODES = [("1", 1), ("V_4", 4), ("A_4", 12), ("S_4", 24)]
NAMES = ["1", r"\operatorname{sgn}", r"\chi_2", r"\chi_3", r"\chi_3'"]
WHERE = [r"\text{all five classes}", r"1,\ (1\,2)(3\,4),\ (1\,2\,3)", r"1,\ (1\,2)(3\,4)", r"1", r"1"]
TARGET = [3, 2, 1, 0, 0]


@figure("a8-ctab-kernels", size=(FULL, 2.2), alt=ALT)
def kernels(c):
    ys = [0.0, 0.75, 1.5, 2.25]
    for (a, b) in zip(ys, ys[1:]):
        c.segment((0, a), (0, b), color="ink", width=0.8)
    for (name, n), y in zip(NODES, ys):
        c.point((0, y), name, pos="left", size="footnotesize")
        c.label((0, y), f"{n}", pos="right", size="scriptsize", color="muted")
    cy = [2.25, 1.5, 0.75, 0.2, -0.2]
    for name, where, k, y in zip(NAMES, WHERE, TARGET, cy):
        c.label((5.4, y), name, pos="center", size="footnotesize")
        c.label((5.8, y), where, pos="right", size="scriptsize", color="muted")
        c.arrow((5.0, y), (0.8, ys[k] + 0.5 * (y - ys[k]) / 4.2), color="accent", width=0.6)
    c.text((5.4, 2.75), "character", pos="center", size="scriptsize", color="muted")
    c.text((7.8, 2.75), "classes with value " + r"$\chi(1)$", pos="center", size="scriptsize", color="muted")
    c.text((0, 2.75), "normal subgroup", pos="center", size="scriptsize", color="muted")
