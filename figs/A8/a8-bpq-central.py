"""A8, Chapter 7, fig:bpq-central. The table of S_4 and its central characters.

The program lists the 24 permutations of {0, 1, 2, 3}, splits them into classes by cycle type, and checks the sizes
1, 6, 3, 8, 6. It computes the five characters (trivial, sign, the degree 2 character through S_3, the standard
character fix - 1, and its product with the sign) and checks their orthonormality. It then computes
omega(C) = |C| chi(g) / chi(1), checks that each is an integer, and checks that omega_chi is a homomorphism of the
class algebra: omega(C) omega(D) = sum_E a_CDE omega(E), with the constants a_CDE counted in the group.
"""

import itertools
from fractions import Fraction as F

from mhb.figlib import FULL, figure

G = list(itertools.permutations(range(4)))


def mul(p, q):
    return tuple(p[q[i]] for i in range(4))


def cycle_type(p):
    seen, out = set(), []
    for i in range(4):
        if i not in seen:
            n, j = 0, i
            while j not in seen:
                seen.add(j)
                j = p[j]
                n += 1
            out.append(n)
    return tuple(sorted(out, reverse=True))


TYPES = [(1, 1, 1, 1), (2, 1, 1), (2, 2), (3, 1), (4,)]
CLASSES = [[g for g in G if cycle_type(g) == t] for t in TYPES]
SIZES = [len(k) for k in CLASSES]
assert SIZES == [1, 6, 3, 8, 6]
TABLE = [[1, 1, 1, 1, 1], [1, -1, 1, 1, -1], [2, 0, 2, -1, 0], [3, 1, -1, 0, -1], [3, -1, -1, 0, 1]]
for x in TABLE:
    for y in TABLE:
        assert sum(n * u * v for n, u, v in zip(SIZES, x, y)) == (24 if x is y else 0)
fix = [sum(1 for i in range(4) if k[0][i] == i) - 1 for k in CLASSES]
assert fix == TABLE[3]
OMEGA = [[F(n * v, row[0]) for n, v in zip(SIZES, row)] for row in TABLE]
assert all(w.denominator == 1 for row in OMEGA for w in row)
assert [[int(w) for w in row] for row in OMEGA] == [[1, 6, 3, 8, 6], [1, -6, 3, 8, -6], [1, 0, 3, -4, 0],
                                                    [1, 2, -1, 0, -2], [1, -2, -1, 0, 2]]
WHERE = {g: i for i, k in enumerate(CLASSES) for g in k}
for c in range(5):
    for d in range(5):
        a = [0] * 5
        for x in CLASSES[c]:
            for y in CLASSES[d]:
                a[WHERE[mul(x, y)]] += 1
        a = [F(v, s) for v, s in zip(a, SIZES)]
        for row in OMEGA:
            assert row[c] * row[d] == sum(a[e] * row[e] for e in range(5))

ALT = ("Two tables side by side. Left: the character table of S 4, with columns 1, (1 2), (1 2)(3 4), (1 2 3), "
       "(1 2 3 4) of sizes 1, 6, 3, 8, 6, and rows 1, 1, 1, 1, 1; 1, minus 1, 1, 1, minus 1; 2, 0, 2, minus 1, 0; "
       "3, 1, minus 1, 0, minus 1; 3, minus 1, minus 1, 0, 1. Right: the central characters, rows 1, 6, 3, 8, 6; "
       "1, minus 6, 3, 8, minus 6; 1, 0, 3, minus 4, 0; 1, 2, minus 1, 0, minus 2; 1, minus 2, minus 1, 0, 2. "
       "The first column on the right is shaded.")

HEAD = ["1", r"(1\,2)", r"(1\,2)(3\,4)", r"(1\,2\,3)", r"(1\,2\,3\,4)"]
NAMES = [r"1", r"\operatorname{sgn}", r"\chi_2", r"\chi_3", r"\chi_3'"]


def table(c, x0, rows, title, shade):
    cw, rh, top = 1.05, 0.44, 1.35
    xs = [x0 + 0.9 + cw * (j + 0.5) for j in range(5)]
    c.text(((xs[0] + xs[-1]) / 2, top + 0.5), title, pos="center", size="footnotesize")
    for x, h, s in zip(xs, HEAD, SIZES):
        c.label((x, top), h, pos="center", size="scriptsize")
        c.label((x, top - 0.34), str(s), pos="center", size="scriptsize", color="muted")
    line = top - 0.56
    c.segment((x0 + 0.2, line), (xs[-1] + cw / 2, line), color="muted", width=0.4)
    c.segment((x0 + 0.9, top + 0.22), (x0 + 0.9, line - rh * 5), color="muted", width=0.4)
    for i, (name, row) in enumerate(zip(NAMES, rows)):
        y = line - rh * (i + 0.5)
        c.label((x0 + 0.5, y), name, pos="center", size="footnotesize")
        for j, (x, v) in enumerate(zip(xs, row)):
            if shade and j == 0:
                c.region([(x - cw / 2 + 0.1, y - rh / 2 + 0.04), (x + cw / 2 - 0.1, y - rh / 2 + 0.04),
                          (x + cw / 2 - 0.1, y + rh / 2 - 0.04), (x - cw / 2 + 0.1, y + rh / 2 - 0.04)],
                         color="accent", k=0.82)
            c.label((x, y), str(int(v)), pos="center", size="footnotesize")


@figure("a8-bpq-central", size=(FULL, 2.0), alt=ALT)
def central(c):
    table(c, 0.0, TABLE, r"characters $\chi(g)$", False)
    table(c, 6.9, OMEGA, r"central characters $\omega_\chi(C)$", True)
