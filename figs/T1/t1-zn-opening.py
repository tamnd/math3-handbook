"""T1, Chapter 1, fig:zn-opening. The multiplication table of Z/12Z.

The cell in the row a and the column b holds ab mod 12. The rows of the four units 1, 5, 7 and 11 are shaded blue:
each holds every residue once. In the rows of the other nonzero classes, the zero divisors 2, 3, 4, 6, 8, 9 and 10,
the cells that hold 0 in a nonzero column are shaded orange. The program checks that the rows of the units are
permutations of 0 to 11, that the units are the classes prime to 12, and that each other nonzero row has a 0 in a
nonzero column.
"""

from math import gcd

from mhb.figlib import FULL, figure, tint

N = 12
T = [[a * b % N for b in range(N)] for a in range(N)]
UNITS = [a for a in range(1, N) if sorted(T[a]) == list(range(N))]
assert UNITS == [a for a in range(1, N) if gcd(a, N) == 1] == [1, 5, 7, 11]
ZD = [a for a in range(1, N) if a not in UNITS]
assert all(any(T[a][b] == 0 for b in range(1, N)) for a in ZD)

BLUE, ORANGE = tint("series1", 0.45), tint("series2", 0.55)

ALT = ("A twelve by twelve table with the headings 0 to 11 for the rows and the columns. The cell in row a and "
       "column b holds the product ab modulo 12. The rows 1, 5, 7 and 11 are shaded blue; each holds the numbers 0 "
       "to 11 once. In the rows 2, 3, 4, 6, 8, 9 and 10, the cells that hold 0 in a column other than 0 are shaded "
       "orange.")


@figure("t1-zn-opening", size=(FULL, 3.4), alt=ALT)
def opening(c):
    s = 0.62
    for a in range(N):
        y = (N - 1 - a) * s
        hcol = "series1" if a in UNITS else ("series2" if a in ZD else "ink")
        c.label((-0.4 * s - 0.1, y + s / 2), str(a), pos="center", size="footnotesize", color=hcol)
        c.label((a * s + s / 2, N * s + 0.25), str(a), pos="center", size="footnotesize")
        for b in range(N):
            v = T[a][b]
            fill = None
            if a in UNITS:
                fill = BLUE
            elif a in ZD and b != 0 and v == 0:
                fill = ORANGE
            c.path([(b * s, y), ((b + 1) * s, y), ((b + 1) * s, y + s), (b * s, y + s)], closed=True,
                   color="light", width=0.5, fill=fill)
            c.label((b * s + s / 2, y + s / 2), str(v), pos="center", size="footnotesize")
    c.label((-0.4 * s - 0.1, N * s + 0.25), r"\cdot", pos="center", size="footnotesize")
