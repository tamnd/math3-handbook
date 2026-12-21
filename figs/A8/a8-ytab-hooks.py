"""A8, Chapter 9, fig:ytab-hooks. The hook lengths of (4, 3, 2, 1).

The program computes the hook length of each box of (4, 3, 2, 1) as the boxes to the right plus the boxes below plus
one, by counting boxes. It checks that the hook of (1, 2) has 5 boxes, that the product of the hook lengths is 4725,
that 10!/4725 = 768, and that 768 equals the number of standard tableaux found by the recurrence over the corners.
"""

from functools import lru_cache
from math import factorial, prod

from mhb.figlib import FULL, figure, tint

LAM = (4, 3, 2, 1)
CELLS = [(i, j) for i, r in enumerate(LAM) for j in range(r)]


def hook_cells(i, j):
    return [(i, jj) for jj in range(j, LAM[i])] + [(ii, j) for ii in range(i + 1, len(LAM)) if LAM[ii] > j]


H = {(i, j): len(hook_cells(i, j)) for i, j in CELLS}


@lru_cache(maxsize=None)
def f(lam):
    if sum(lam) == 0:
        return 1
    tot = 0
    for i in range(len(lam)):
        if lam[i] and (i == len(lam) - 1 or lam[i] > lam[i + 1]):
            mu = list(lam)
            mu[i] -= 1
            tot += f(tuple(mu))
    return tot


SHADED = hook_cells(0, 1)
assert H[(0, 1)] == 5 == len(SHADED)
assert prod(H.values()) == 4725 and factorial(10) // 4725 == 768 == f(LAM)

ALT = ("The diagram of 4 3 2 1 with a number in each box. The rows read 7 5 3 1; 5 3 1; 3 1; and 1. The boxes of "
       "the hook of the second box of the first row are tinted: that box, the two boxes to its right and the two "
       "boxes below it.")


@figure("a8-ytab-hooks", size=(FULL, 2.0), alt=ALT)
def hooks(c):
    b = 0.5
    for (i, j) in CELLS:
        x, y = j * b, -i * b
        fill = tint("accent", 0.6 if (i, j) == (0, 1) else 0.8) if (i, j) in SHADED else None
        c.polygon([(x, y), (x + b, y), (x + b, y - b), (x, y - b)], fill=fill, color="ink", width=0.6)
        c.label((x + b / 2, y - b / 2), str(H[(i, j)]), pos="center", size="small")
