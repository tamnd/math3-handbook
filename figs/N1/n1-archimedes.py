"""N1, Chapter 1, fig:reals-archimedes. Copies of a small length pass a large one.

Steps of length a = 0.7 from 0, and the point b = 4.5. The method: the program finds the least n with n a > b and
checks that it is 7, with 6 a = 4.2 < b.
"""

from fractions import Fraction

from mhb.figlib import FULL, figure, style

A, B = Fraction(7, 10), Fraction(9, 2)
N = next(n for n in range(1, 100) if n * A > B)
assert N == 7 and 6 * A == Fraction(21, 5) < B

ALT = ("A number line from 0 to 5. Seven arrows of equal length 0.7 follow each other from 0; the first six end "
       "before the marked point b = 4.5, and the seventh, drawn in colour, ends at 4.9, past b.")


@figure("n1-archimedes", size=(FULL, 1.0), alt=ALT)
def archimedes(c):
    c.number_line(0, 5)
    for k in range(N):
        col = "accent" if k == N - 1 else "ink"
        c.arrow((float(k * A), 0.35), (float((k + 1) * A), 0.35), color=col,
                width=style.CURVE if k == N - 1 else style.VECTOR)
    c.label((float(A) / 2, 0.35), "a", pos="above", gap=3)
    c.helper((float(B), -0.1), (float(B), 0.8))
    c.point((float(B), 0), "b", pos="below right", color="accent", r=2.0)
    c.label((float(N * A), 0.35), "7a", pos="above right", color="accent", gap=2)
