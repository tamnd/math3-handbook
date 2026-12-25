"""G9, Chapter 10, fig:exot-orders. The orders of the groups of homotopy spheres for n = 5, ..., 20.

The heights are logarithms, so the logarithm of the product is the sum of the two parts of a bar. The program computes the orders of the
groups of boundaries in the dimensions 7, 11, 15 and 19 from the numbers of Bernoulli and compares the products with the table.
"""

import math
from fractions import Fraction

from mhb.figlib import FULL, figure

ORDER = dict(zip(range(5, 21), [1, 1, 28, 2, 8, 6, 992, 1, 3, 2, 16256, 2, 16, 16, 523264, 24], strict=True))
REST = dict(zip(range(5, 21), [1, 1, 1, 2, 4, 6, 1, 1, 3, 2, 2, 2, 8, 16, 2, 24], strict=True))
B = [Fraction(1)]
for m in range(1, 11):
    B.append(-sum(math.comb(m + 1, i) * B[i] for i in range(m)) / (m + 1))
BOUND = {n: 1 for n in ORDER} | {9: 2, 17: 2}
for k in range(2, 6):
    BOUND[4 * k - 1] = 2 ** (2 * k - 2) * (2 ** (2 * k - 1) - 1) * (4 * abs(B[2 * k]) / k).numerator
assert all(BOUND[n] * REST[n] == ORDER[n] for n in ORDER)

ALT = ("A bar chart for the dimensions 5 to 20 with a logarithmic scale. The values are 1, 1, 28, 2, 8, 6, 992, 1, 3, 2, 16256, 2, 16, 16, "
       "523264 and 24. The bars at 7 and 11 are dark, those at 15 and 19 are dark with a short light part on top. The bars at 9 and 17 are "
       "dark only up to 2, and the other bars are light.")
U = 0.95                                                        # the height of a factor 10


@figure("g9-exot-orders", size=(FULL, 2.7), alt=ALT)
def orders(a):
    for e in range(1, 6):
        a.segment((4.3, e * U), (20.6, e * U), color="light", width=0.4)
        a.label((4.3, e * U), "10" if e == 1 else f"10^{e}", pos="left", gap=3)
    for n, total in ORDER.items():
        low, high = U * math.log10(BOUND[n]), U * math.log10(total)
        for y0, y1, k in ((0, low, 75), (low, high, 25)):
            if y1 > y0:
                a.path([(n - 0.33, y0), (n + 0.33, y0), (n + 0.33, y1), (n - 0.33, y1)], color="series1", width=0.6, closed=True,
                       fill=f"series1!{k}!white")
        a.label((n, high), str(total), pos="above", gap=2, halo=True, size="footnotesize")
        a.label((n, 0), str(n), pos="below", gap=4)
    a.segment((4.3, 0), (20.6, 0), color="ink", width=0.6)
    a.label((4.3, 0), "1", pos="left", gap=3)
    a.label((20.7, 0), "n", pos="right", gap=3)
