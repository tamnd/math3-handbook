"""A9, Chapter 12, fig:wchf-tensor-sl3. The weights of the tensor square of C^3 as a sum of two modules of sl_3.

The program adds the weights of C^3 in pairs, and checks that the multiplicities are the sums of those of the symmetric and
of the exterior square.
"""

import math
from collections import Counter

from mhb.figlib import FULL, figure, tint

EPS = [(math.cos(math.radians(a)), math.sin(math.radians(a))) for a in (30, 150, 270)]
S = 0.42


def weight(i, j):
    return tuple((k == i) + (k == j) for k in range(3))


ALL = Counter(weight(i, j) for i in range(3) for j in range(3))
SYM = Counter(weight(i, j) for i in range(3) for j in range(i, 3))
EXT = Counter(weight(i, j) for i in range(3) for j in range(i + 1, 3))
assert ALL == SYM + EXT and [sum(x.values()) for x in (ALL, SYM, EXT)] == [9, 6, 3]
assert sorted(ALL.values()) == [1, 1, 1, 2, 2, 2]
ALT = ("Three triangles of weights with an equality sign and a plus sign between them. The first has multiplicity 1 at its "
       "corners and 2 at the middles of its sides. The second has six weights with multiplicity 1, three corners and three "
       "middles. The third has only the three middles, with multiplicity 1. They are C^3 tensor C^3, L(2, 0) and L(0, 1).")


def at(w, ox):
    x, y = (S * sum(k * e[i] for k, e in zip(w, EPS)) for i in (0, 1))
    return ox + x, y


@figure("a9-wchf-tensor-sl3", size=(FULL, 2.5), alt=ALT)
def tensor(c):
    xs = (0.0, 2.35, 4.7)
    names = (r"\mathbb{C}^3 \otimes \mathbb{C}^3", r"S^2\mathbb{C}^3 = L(2, 0)", r"\Lambda^2\mathbb{C}^3 = L(0, 1)")
    corners = [(2, 0, 0), (0, 2, 0), (0, 0, 2)]
    middles = [(1, 1, 0), (0, 1, 1), (1, 0, 1)]
    for ox, name, mult in zip(xs, names, (ALL, SYM, EXT)):
        c.polygon([at(w, ox) for w in corners], fill="white" if mult is EXT else tint("accent", 0.93), color="light", width=0.6)
        if mult is EXT:
            c.polygon([at(w, ox) for w in middles], fill=tint("accent", 0.85), color="muted", width=0.5)
        for w, m in mult.items():
            c.circle(at(w, ox), 0.14, fill="white", color="accent" if w in middles else "ink", width=1.2 if m == 2 else 0.8)
            c.label(at(w, ox), str(m), pos="center", size="footnotesize")
        c.label((ox, -1.25), name, pos="center", size="small")
    c.label((1.17, 0), "=", pos="center", size="small")
    c.label((3.52, 0), "+", pos="center", size="small")
