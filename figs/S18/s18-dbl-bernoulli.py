"""S18, Chapter 1, fig:dbl-bernoulli (04-dbl-linear.md).

Points (n, 1.2^n) for n = 0..10 and the line y = 1 + 0.2x.
"""
from mhb.figlib import FULL, figure

pts = [(n, 1.2 ** n) for n in range(11)]
assert all(y >= 1 + 0.2 * n - 1e-12 for n, y in pts)
assert abs(pts[1][1] - 1.2) < 1e-12 and pts[10][1] > 6


@figure("s18-dbl-bernoulli", size=(FULL * 0.8, 2.6), alt="Eleven points for 1.2 to the power n, n from 0 to 10, rising from 1 to about 6.2, and the straight line 1 plus 0.2 n, rising from 1 to 3. The points touch the line at n equal to 0 and 1 and lie above it after that.")
def bernoulli(c):
    c.axes(0, 10.7, 0, 6.8, xlabel="n", ylabel="", xticks=[2, 4, 6, 8, 10], yticks=[1, 2, 3, 4, 5, 6])
    c.function(lambda x: 1 + 0.2 * x, 0, 10.5, color="series2")
    c.points(pts, color="series1")
    c.label((9, 1 + 0.2 * 9), "1 + 0.2n", pos="above left", color="series2", size="footnotesize")
    c.label(pts[10], "1.2^n", pos="left", color="series1", size="footnotesize")
