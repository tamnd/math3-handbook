"""A8, Chapter 8, fig:symr-opening. The five partitions of 4 as Young diagrams, with a permutation of each cycle type
and the size of its class in S_4.

The program lists the partitions of 4 in decreasing lexicographic order, builds S_4 as the permutations of {0, 1, 2, 3}
and sorts them by cycle type. It checks that the five class sizes are 6, 8, 3, 6, 1 for (4), (3, 1), (2, 2), (2, 1, 1),
(1, 1, 1, 1), that they add up to 24, and that each size is 24 / z_lambda.
"""

import itertools
from math import factorial

from mhb.figlib import FULL, figure, tint

N = 4


def partitions(n, m=None):
    m = n if m is None else m
    if n == 0:
        return [()]
    return [(k,) + r for k in range(min(n, m), 0, -1) for r in partitions(n - k, k)]


def cycle_type(p):
    seen, out = set(), []
    for i in range(len(p)):
        if i not in seen:
            k, j = 0, i
            while j not in seen:
                seen.add(j)
                j = p[j]
                k += 1
            out.append(k)
    return tuple(sorted(out, reverse=True))


def z(lam):
    out = 1
    for k in set(lam):
        m = lam.count(k)
        out *= k ** m * factorial(m)
    return out


PARTS = partitions(N)
assert PARTS == [(4,), (3, 1), (2, 2), (2, 1, 1), (1, 1, 1, 1)]
COUNT = {lam: 0 for lam in PARTS}
for p in itertools.permutations(range(N)):
    COUNT[cycle_type(p)] += 1
SIZES = [COUNT[lam] for lam in PARTS]
assert SIZES == [6, 8, 3, 6, 1] and sum(SIZES) == factorial(N)
assert all(COUNT[lam] == factorial(N) // z(lam) for lam in PARTS)
PERMS = [r"(1\ 2\ 3\ 4)", r"(1\ 2\ 3)", r"(1\ 2)(3\ 4)", r"(1\ 2)", "1"]

ALT = ("Five Young diagrams in a row: (4), a row of four boxes; (3, 1); (2, 2); (2, 1, 1); and (1, 1, 1, 1), a column "
       "of four boxes. Below each are a permutation of that cycle type and its class size: (1 2 3 4) with 6, (1 2 3) "
       "with 8, (1 2)(3 4) with 3, (1 2) with 6, and 1 with 1.")


@figure("a8-symr-opening", size=(FULL, 2.0), alt=ALT)
def opening(c):
    b, gap = 0.5, 2.7
    for k, lam in enumerate(PARTS):
        x0 = k * gap + (gap - b * lam[0]) / 2
        for i, row in enumerate(lam):
            for j in range(row):
                x, y = x0 + j * b, -i * b
                c.polygon([(x, y), (x + b, y), (x + b, y - b), (x, y - b)], fill=tint("accent", 0.8),
                          color="ink", width=0.8)
        xc = k * gap + gap / 2
        c.label((xc, -4 * b - 0.45), PERMS[k], pos="center", size="footnotesize")
        c.text((xc, -4 * b - 1.05), f"{SIZES[k]} element" + ("s" if SIZES[k] > 1 else ""), pos="center", size="footnotesize", color="muted")
