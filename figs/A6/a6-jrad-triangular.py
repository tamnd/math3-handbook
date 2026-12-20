"""A6, Chapter 12, fig:jrad-triangular. The powers J, J^2, J^3 of the radical of T_4(k).

The program works with the matrix units E_ij. The radical J is spanned by the E_ij with i < j. It computes J^m as the
span of all products of m such units, and checks that J^m is spanned by the E_ij with j - i >= m: 6 units for J, 3 for
J^2, 1 for J^3 and none for J^4. Each grid draws the positions of J^m in the accent colour and the other positions as
small grey dots.
"""

from itertools import product

from mhb.figlib import FULL, figure

N = 4
UNITS = [(i, j) for i in range(N) for j in range(N) if i < j]


def times(a, b):
    """The product of two sets of matrix units, as a set of units (E_ij E_kl = E_il when j = k)."""
    return {(i, l) for (i, j), (k, l) in product(a, b) if j == k}


powers = [set(UNITS)]
while powers[-1]:
    powers.append(times(powers[-1], UNITS))
assert [len(P) for P in powers] == [6, 3, 1, 0]
for m, P in enumerate(powers, start=1):
    assert P == {(i, j) for i in range(N) for j in range(N) if j - i >= m}

ALT = ("Three 4 by 4 grids of dots, labelled J, J squared and J cubed. In J the six positions above the diagonal are in "
       "the accent colour, in J squared the three positions two or more steps above the diagonal, and in J cubed only "
       "the top right corner. The other positions are small grey dots. Under the grids: 6, 3 and 1 entries.")

D = 0.36


@figure("a6-jrad-triangular", size=(FULL, 1.9), alt=ALT)
def triangular(c):
    names = ["J", "J^2", "J^3"]
    for m, (P, name) in enumerate(zip(powers[:3], names)):
        x0 = m * (N * D + 0.9)
        for i in range(N):
            for j in range(N):
                p = (x0 + j * D, -i * D)
                if (i, j) in P:
                    c.point(p, color="accent", r=2.3)
                else:
                    c.point(p, color="light", r=1.3)
        c.label((x0 + 1.5 * D, 0.32), name, pos="center", size="footnotesize")
        c.label((x0 + 1.5 * D, -3 * D - 0.35), f"{len(P)}", pos="center", size="footnotesize", color="accent")
