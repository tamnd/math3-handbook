"""A8, Chapter 8, fig:symr-tabloids. The six tabloids of shape (2, 2).

The program lists the tabloids of shape (2, 2) as the 2-element subsets of {1, 2, 3, 4} for the top row, with the rest
in the bottom row, and checks that there are 4! / (2! 2!) = 6. It lets S_4 act on them and checks that the orbit of
{1, 2} over {3, 4} is all six, and that its stabilizer has 4 elements and maps {1, 2} and {3, 4} onto themselves, so it
is the Young subgroup S_(2, 2).
"""

import itertools
from math import factorial

from mhb.figlib import FULL, figure, tint

TOPS = [frozenset(s) for s in itertools.combinations(range(1, 5), 2)]
assert len(TOPS) == factorial(4) // (factorial(2) * factorial(2)) == 6
S4 = list(itertools.permutations(range(1, 5)))


def act(g, top):
    return frozenset(g[i - 1] for i in top)


T0 = frozenset({1, 2})
assert {act(g, T0) for g in S4} == set(TOPS)
STAB = [g for g in S4 if act(g, T0) == T0]
assert len(STAB) == 4 and all({g[0], g[1]} == {1, 2} and {g[2], g[3]} == {3, 4} for g in STAB)

ALT = ("Six tabloids in a row. Each has two rows of two numbers, with a line above and below each row and no lines "
       "between the numbers. The top rows are 1 2, 1 3, 1 4, 2 3, 2 4 and 3 4, and the bottom rows hold the other two "
       "numbers. The first tabloid, 1 2 over 3 4, is tinted.")


@figure("a8-symr-tabloids", size=(FULL, 1.3), alt=ALT)
def tabloids(c):
    w, h, gap = 1.3, 0.55, 2.15
    for k, top in enumerate(TOPS):
        bottom = sorted(set(range(1, 5)) - top)
        x0 = k * gap
        if top == T0:
            c.polygon([(x0 - 0.1, -2 * h - 0.08), (x0 + w + 0.1, -2 * h - 0.08), (x0 + w + 0.1, 0.08),
                       (x0 - 0.1, 0.08)], fill=tint("accent", 0.8), color=None, layer=0)
        for i, row in enumerate([sorted(top), bottom]):
            y = -i * h
            c.segment((x0, y), (x0 + w, y), color="ink", width=0.8)
            c.label((x0 + w / 2, y - h / 2), r"\ \ ".join(str(a) for a in row), pos="center", size="small")
        c.segment((x0, -2 * h), (x0 + w, -2 * h), color="ink", width=0.8)
