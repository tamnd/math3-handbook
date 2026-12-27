"""S21, Chapter 5, fig:bnt-opening (index.md).

Rows 0 to 5 of Pascal's triangle on the left, and the powers 11^0 to 11^5 on the right. Up to 11^4 the digits of
the power are the numbers of the row. In row 5 the numbers 10 do not fit in one digit, and 11^5 = 161051.
"""
from math import comb

from mhb.figlib import WIDE, figure

ROWS = 6
powers = [11 ** n for n in range(ROWS)]
assert powers[4] == 14641 and powers[5] == 161051
assert sum(comb(5, k) * 10 ** (5 - k) for k in range(6)) == 161051


@figure("s21-bnt-opening", size=(WIDE, 2.2), alt="On the left, rows 0 to 5 of Pascal's triangle: 1; 1 1; 1 2 1; 1 3 3 1; 1 4 6 4 1; 1 5 10 10 5 1. On the right, the powers of 11 from 11 to the power 0 up to 11 to the power 5: 1, 11, 121, 1331, 14641 and 161051. The first five powers repeat the digits of the rows; the last one does not, and row 5 and this number are in colour.")
def opening(c):
    for n in range(ROWS):
        y = -n * 0.62
        for k in range(n + 1):
            x = (k - n / 2) * 0.78
            c.label((x, y), str(comb(n, k)), pos="center", size="small",
                    color="ink" if n < 5 else "accent")
        c.label((3.4, y), f"11^{n}", pos="left", size="small")
        c.label((3.6, y), f"= {powers[n]}", pos="right", size="small",
                color="ink" if n < 5 else "accent")
    c.label((0, 0.6), "\\text{row } n", pos="center", size="small")
    c.label((3.5, 0.6), "11^n", pos="center", size="small")
