"""A6, Chapter 10, fig:ssm-not-semisimple. The module F_2[C_2] and its submodules.

Left: the four elements 0, 1, g, 1 + g as vectors (a, b) = a + b g over F_2. Multiplication by g swaps 1 and g and
fixes 0 and 1 + g. Right: the submodules 0, L, F_2[C_2]. The program lists the subsets closed under addition and g
and checks that they are exactly these three.
"""

from itertools import combinations

from mhb.figlib import FULL, figure

ELTS = [(0, 0), (1, 0), (0, 1), (1, 1)]


def add(u, v):
    return ((u[0] + v[0]) % 2, (u[1] + v[1]) % 2)


def mul_g(u):
    return (u[1], u[0])


SUBS = []
for n in range(1, 5):
    for s in combinations(ELTS, n):
        s = set(s)
        if (0, 0) in s and all(add(u, v) in s for u in s for v in s) and all(mul_g(u) in s for u in s):
            SUBS.append(s)
assert sorted(len(s) for s in SUBS) == [1, 2, 4] and {(0, 0), (1, 1)} in SUBS

ALT = ("Two panels. Left: four dots at the corners of a square, labelled 0, 1, g and 1 plus g. A double arrow joins "
       "1 and g, since multiplication by g swaps them, and a dashed line joins 0 and 1 plus g, the two elements that "
       "g fixes. Right: a chain of three submodules, F 2 of C 2 at the top, L in the accent colour in the middle, "
       "and 0 at the bottom.")

NAME = {(0, 0): "0", (1, 0): "1", (0, 1): "g", (1, 1): "1 + g"}
POS = {(0, 0): "below left", (1, 0): "below right", (0, 1): "above left", (1, 1): "above right"}


@figure("a6-ssm-not-semisimple", size=(FULL, 1.7), alt=ALT)
def not_semisimple(c):
    for u in ELTS:
        hot = u == (1, 1) or u == (0, 0)
        c.point(u, NAME[u], pos=POS[u], color="accent" if hot else "ink", size="footnotesize")
    c.arrow((0.92, 0.08), (0.08, 0.92), color="ink", width=0.6, both=True)
    c.label((0.3, 0.7), "g", pos="above right", size="footnotesize")
    c.path([(0.06, 0.06), (0.94, 0.94)], color="accent", width=0.8, dash="dashed")
    x = 2.3
    names = [r"\mathbb{F}_2[C_2]", r"L = \{0, 1 + g\}", "0"]
    for i in range(2):
        c.path([(x, 1.0 - 0.6 * i - 0.12), (x, 1.0 - 0.6 * (i + 1) + 0.12)], color="muted", width=0.6)
    for i, n in enumerate(names):
        c.label((x, 1.0 - 0.6 * i), n, pos="center", size="footnotesize", color="accent" if i == 1 else "ink")
