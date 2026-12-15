"""A3, Chapter 1, fig:grp-units-table. The multiplication table of U(15), the units modulo 15.

The eight units are 1, 2, 4, 7, 8, 11, 13, 14, the numbers from 1 to 14 prime to 15. The cell in the row a and the
column b holds ab mod 15 and is coloured by the order of that product: 1 (dark), 2 (blue) or 4 (orange). The cell
with the entry 1 in each row is ringed; its column is the inverse of the row. The program checks closure, that each
row is a permutation of the units, and the orders.
"""

from math import gcd

from mhb.figlib import figure, style, tint

N = 15
U = [a for a in range(1, N) if gcd(a, N) == 1]
assert U == [1, 2, 4, 7, 8, 11, 13, 14]
T = [[a * b % N for b in U] for a in U]
assert all(sorted(row) == U for row in T)


def order(a):
    k, x = 1, a
    while x != 1:
        x, k = x * a % N, k + 1
    return k


ORD = {a: order(a) for a in U}
assert sorted(ORD.values()) == [1, 2, 2, 2, 4, 4, 4, 4]
COL = {1: tint("ink", 0.7), 2: tint("series1", 0.65), 4: tint("series2", 0.65)}

ALT = ("An eight by eight table with headings 1, 2, 4, 7, 8, 11, 13, 14. Each cell holds the product mod 15 and is "
       "shaded by the order of the product: grey for 1, blue for order 2, orange for order 4. In each row one cell "
       "holding 1 is ringed.")


@figure("a3-grp-units-table", size=(3.6, 3.2), alt=ALT)
def units(c):
    n = len(U)
    for i, a in enumerate(U):
        y = n - 1 - i
        c.label((-0.55, y + 0.5), str(a), pos="center", size="footnotesize")
        c.label((i + 0.5, n + 0.45), str(a), pos="center", size="footnotesize")
        for j in range(n):
            v = T[i][j]
            c.path([(j, y), (j + 1, y), (j + 1, y + 1), (j, y + 1)], closed=True, color="white", width=0.6,
                   fill=COL[ORD[v]])
            c.label((j + 0.5, y + 0.5), str(v), pos="center", size="footnotesize")
            if v == 1:
                c.circle((j + 0.5, y + 0.5), 0.4, color="ink", width=style.VECTOR)
    c.label((-0.55, n + 0.45), r"\cdot", pos="center", size="footnotesize")
