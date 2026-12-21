"""A8, Chapter 3, fig:chor-fixed-points. The permutation character of S_4 on {1, 2, 3, 4} as a bar chart.

The program lists the 24 permutations, sorts them into classes by cycle type, and checks the class sizes 1, 6, 3, 8, 6
and the fixed point counts 4, 2, 0, 1, 0 of the chosen elements 1, (1 2), (1 2)(3 4), (1 2 3), (1 2 3 4). It also
checks that the count is constant on each class, and that the norm of the character is 2, as Section 3.3 states.
"""

import itertools
from fractions import Fraction

from mhb.figlib import FULL, figure

PERMS = [dict(zip((1, 2, 3, 4), p)) for p in itertools.permutations((1, 2, 3, 4))]


def cycle_type(g):
    seen, out = set(), []
    for i in (1, 2, 3, 4):
        if i not in seen:
            n, j = 0, i
            while j not in seen:
                seen.add(j)
                j = g[j]
                n += 1
            out.append(n)
    return tuple(sorted(out, reverse=True))


def fixed(g):
    return [i for i in (1, 2, 3, 4) if g[i] == i]


CHOSEN = [("1", {1: 1, 2: 2, 3: 3, 4: 4}), (r"(1\ 2)", {1: 2, 2: 1, 3: 3, 4: 4}),
          (r"(1\ 2)(3\ 4)", {1: 2, 2: 1, 3: 4, 4: 3}), (r"(1\ 2\ 3)", {1: 2, 2: 3, 3: 1, 4: 4}),
          (r"(1\ 2\ 3\ 4)", {1: 2, 2: 3, 3: 4, 4: 1})]
SIZES = [sum(1 for h in PERMS if cycle_type(h) == cycle_type(g)) for _, g in CHOSEN]
VALUES = [len(fixed(g)) for _, g in CHOSEN]
assert SIZES == [1, 6, 3, 8, 6] and sum(SIZES) == 24
assert VALUES == [4, 2, 0, 1, 0]
for h in PERMS:
    k = [cycle_type(g) for _, g in CHOSEN].index(cycle_type(h))
    assert len(fixed(h)) == VALUES[k]
assert Fraction(sum(len(fixed(h)) ** 2 for h in PERMS), 24) == 2

ALT = ("A bar chart over the five classes of S 4: the identity, transpositions, double transpositions, 3 cycles "
       "and 4 cycles, with the class sizes 1, 6, 3, 8, 6 below. The bars have heights 4, 2, 0, 1, 0. Inside each bar "
       "the fixed points of the chosen element are dots with their numbers: 1 to 4, then 3 and 4, then 4.")


@figure("a8-chor-fixed-points", size=(0.8 * FULL, 2.4), alt=ALT)
def fixed_points(c):
    w = 1.0
    c.segment((-0.3, 0), (5 * 1.6 - 0.3, 0), color="ink", width=0.6)
    for k, (name, g) in enumerate(CHOSEN):
        x = 1.6 * k + 0.5
        v = VALUES[k]
        if v:
            c.polygon([(x - w / 2, 0), (x + w / 2, 0), (x + w / 2, v), (x - w / 2, v)], fill="accent!20",
                      color="accent", width=0.6)
        for j, i in enumerate(fixed(g)):
            c.point((x, j + 0.5), color="accent", r=1.8)
            c.label((x + 0.14, j + 0.5), str(i), pos="right", size="scriptsize")
        c.label((x, v), str(v), pos="above", size="footnotesize")
        c.label((x, -0.35), name, pos="center", size="scriptsize")
        c.label((x, -0.85), rf"|C| = {SIZES[k]}", pos="center", size="scriptsize", color="muted")
