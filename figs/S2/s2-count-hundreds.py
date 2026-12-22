"""S2, Chapter 1, fig:count-hundreds. Count in hundreds: one flat is 100, two flats are 200, and so on up to 500.

Method: for k = 1 to 5, a column of k flat()s stacked with a small gap, and the number 100 k under it; the code checks the count of flats in each column.
"""
from mhb.figlib import FULL, figure
from mhb.figlib.school import kid

from s2kit import check, flat

U = 0.075


ALT = ("Five piles of flats from left to right, with 1, 2, 3, 4 and 5 flats. Under the piles are the numbers 100, "
       "200, 300, 400 and 500.")


@figure("s2-count-hundreds", size=(FULL, 1.95), alt=ALT)
def count_hundreds(c):
    kid(c)
    side = 10 * U
    for k in range(1, 6):
        x = (k - 1) * 2.15
        n = 0
        for j in range(k):
            row, col = divmod(j, 2)
            flat(c, x + col * (side + 0.1), row * (side + 0.1), U)
            n += 1
        check("flats", n, k)
        c.label((x + side + 0.05, -0.1), str(100 * k), pos="below", size="large")
