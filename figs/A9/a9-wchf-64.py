"""A9, Chapter 12, fig:wchf-64. The weights of the module L(3, 3) of sl_3 with their multiplicities.

The program computes the multiplicities with Kostant's formula, and checks the 37 weights, the shells of 18, 12, 6 and 1
weights with the multiplicities 1, 2, 3 and 4, and the dimension 64.
"""

import math
from collections import Counter
from itertools import permutations

from mhb.figlib import FULL, figure, tint

EPS = [(math.cos(math.radians(a)), math.sin(math.radians(a))) for a in (30, 150, 270)]
S = 0.52
TOP, RHO = (3, 0, -3), (1, 0, -1)


def partition(g):
    a, b = g[0], g[0] + g[1]         # g = a alpha_1 + b alpha_2
    return min(a, b) + 1 if min(a, b) >= 0 else 0


def sign(s):
    return (-1) ** sum(s[i] > s[j] for i in range(3) for j in range(i + 1, 3))


def multiplicity(mu):
    top = tuple(t + r for t, r in zip(TOP, RHO))
    return sum(sign(s) * partition(tuple(top[s[i]] - mu[i] - RHO[i] for i in range(3))) for s in permutations(range(3)))


MULT = {}
for x in range(-7, 8):
    for y in range(-7, 8):
        if multiplicity((x, y, -x - y)):
            MULT[x, y, -x - y] = multiplicity((x, y, -x - y))
assert len(MULT) == 37 and sum(MULT.values()) == 64 and Counter(MULT.values()) == {1: 18, 2: 12, 3: 6, 4: 1}
assert all(MULT[p] == m for w, m in MULT.items() for p in permutations(w))
NAMES = {(3, 0, -3): "(3, 3)", (3, -1, -2): "(4, 1)", (2, 1, -3): "(1, 4)", (2, 0, -2): "(2, 2)", (2, -1, -1): "(3, 0)",
         (1, 1, -2): "(0, 3)", (1, 0, -1): "(1, 1)"}
assert all((w[0] - w[1], w[1] - w[2]) == tuple(map(int, n.strip("()").split(","))) for w, n in NAMES.items())
ALT = ("Thirty-seven weights of sl_3 in four nested hexagonal shells. The 18 weights of the outer shell have multiplicity 1, "
       "the next 12 have multiplicity 2, the next 6 have multiplicity 3, and the center has multiplicity 4. The circles of the "
       "dominant weights (3, 3), (4, 1), (1, 4), (2, 2), (3, 0), (0, 3), (1, 1) and (0, 0) are colored.")


def at(w):
    return tuple(S * sum(k * e[i] for k, e in zip(w, EPS)) for i in (0, 1))


@figure("a9-wchf-64", size=(FULL, 3.6), alt=ALT)
def module(c):
    for m in (3, 2, 1):
        ring = sorted(set(permutations((m, 0, -m))), key=lambda w: math.atan2(at(w)[1], at(w)[0]))
        assert all(MULT[w] == 4 - m for w in ring)
        c.polygon([at(w) for w in ring], fill=tint("accent", 0.72 + 0.075 * m), color="muted", width=0.5)
    for w, m in MULT.items():
        c.circle(at(w), 0.15, fill="white", color="accent" if w in NAMES or m == 4 else "ink", width=1.2 if w in NAMES or m == 4 else 0.7)
        c.label(at(w), str(m), pos="center", size="footnotesize")
    for w in ((3, 0, -3), (3, -1, -2)):
        c.label(at(w), NAMES[w], pos="right", size="footnotesize", gap=12, color="accent")
    c.label(at((2, 1, -3)), NAMES[2, 1, -3], pos="above", size="footnotesize", gap=11, color="accent")
