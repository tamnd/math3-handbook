"""D1, Chapter 7, fig:gf-egf-derangements. A permutation of [7] split into its fixed points and a derangement.

The permutation sends 1 to 3, 2 to 2, 3 to 1, 4 to 6, 5 to 5, 6 to 7 and 7 to 4. Its fixed points are 2 and 5, and on
the other five numbers it is a derangement. The method: the program checks this split, and it checks the count
n! = sum of C(n, k) D_{n-k} that the split gives, for n <= 10, with D_n counted by brute force for n <= 7 and by the
rule D_n = n D_{n-1} + (-1)^n for larger n.
"""

from itertools import permutations
from math import comb, factorial

from mhb.figlib import WIDE, figure, style

SIGMA = {1: 3, 2: 2, 3: 1, 4: 6, 5: 5, 6: 7, 7: 4}
FIXED = [i for i in SIGMA if SIGMA[i] == i]
assert FIXED == [2, 5] and sorted(SIGMA.values()) == list(range(1, 8))

D = [sum(all(p[i] != i for i in range(n)) for p in permutations(range(n))) for n in range(8)]
for n in range(8, 11):
    D.append(n * D[-1] + (-1) ** n)
assert D[:8] == [1, 0, 1, 2, 9, 44, 265, 1854]
assert all(factorial(n) == sum(comb(n, k) * D[n - k] for k in range(n + 1)) for n in range(11))

ALT = ("Two rows of the numbers 1 to 7, one above the other. Arrows go from each number in the top row to its image "
       "in the bottom row. The arrows from 2 and from 5 go straight down and are grey; the other five arrows cross "
       "and are coloured. Labels name 2 and 5 the fixed points and the rest a derangement of 1, 3, 4, 6 and 7.")

DX, H = 0.62, 0.9


@figure("d1-egf-derangements", size=(WIDE, 1.6), alt=ALT)
def egf_derangements(c):
    for i in range(1, 8):
        c.label(((i - 1) * DX, H), str(i), pos="center")
        c.label(((i - 1) * DX, 0), str(i), pos="center")
    for i, j in SIGMA.items():
        fixed = i == j
        c.arrow(((i - 1) * DX, H - 0.13), ((j - 1) * DX, 0.13), color="muted" if fixed else "accent",
                width=style.CTRL if fixed else style.VECTOR)
    c.text((7 * DX, H / 2 + 0.15), "fixed points: 2 and 5", pos="right", size="footnotesize")
    c.text((7 * DX, H / 2 - 0.15), "a derangement of 1, 3, 4, 6, 7", pos="right", size="footnotesize", color="accent")
