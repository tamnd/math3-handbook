"""S15, Chapter 5, fig:fac-pairs.

The rectangles of 12 unit squares with whole number sides: 1 by 12, 2 by 6, 3 by 4, with the sums of the sides
13, 8 and 7. The rectangle 3 by 4 (sum 7, the pair of x^2 + 7x + 12) is in the accent colour.
"""
from mhb.figlib import WIDE, figure, style

PAIRS = [(1, 12), (2, 6), (3, 4)]
assert all(p * q == 12 for p, q in PAIRS) and [p + q for p, q in PAIRS] == [13, 8, 7]
U = 0.3


@figure("s15-fac-pairs", size=(WIDE, 1.3), alt="Three rectangles made of 12 small squares each: one row of 12, two rows of 6, and three rows of 4. Under them the sums 1 plus 12 equals 13, 2 plus 6 equals 8, and 3 plus 4 equals 7; the last rectangle is shaded darker.")
def pairs(c):
    x0 = 0.0
    for p, q in PAIRS:
        best = p + q == 7
        for i in range(q):
            for j in range(p):
                c.region([(x0 + i * U, j * U), (x0 + (i + 1) * U, j * U), (x0 + (i + 1) * U, (j + 1) * U),
                          (x0 + i * U, (j + 1) * U)], color="accent", k=0.7 if best else 0.92, edge="ink",
                         width=style.CONSTR)
        c.label((x0 + q * U / 2, 0), f"{p} + {q} = {p + q}", pos="below", size="footnotesize",
                color="accent" if best else "ink")
        x0 += q * U + 0.6
