"""S17, Chapter 8, fig:rft-two-remainders (01-rft-remainder.md).

p(x) = x^3 - 3x^2 + 4x + 1 has p(1) = 3 and p(2) = 5. Its remainder on division by (x - 1)(x - 2) is 2x + 1, the
line through (1, 3) and (2, 5): p(x) = (x - 1)(x - 2)x + 2x + 1.
"""
from mhb.figlib import WIDE, figure

p = lambda x: x**3 - 3 * x**2 + 4 * x + 1
r = lambda x: 2 * x + 1
for x in range(-4, 8):
    assert p(x) == (x - 1) * (x - 2) * x + r(x)
assert (p(1), p(2)) == (3, 5)


@figure("s17-rft-two-remainders", size=(WIDE, 2.8), aspect="auto", alt="The graph of a cubic and the line y equals 2x plus 1. They meet at the marked points (1, 3) and (2, 5), and also at x equals 0.")
def two(c):
    c.axes(-0.8, 3.2, -2, 9, xticks=[1, 2, 3], yticks=[2, 4, 6, 8], grid=True)
    c.function(p, -0.6, 3.0, color="series1", ymax=9)
    c.function(r, -0.8, 3.2, color="series2", ymax=9)
    c.point((1, 3), label="(1, 3)", pos="below right", color="ink", r=2.0)
    c.point((2, 5), label="(2, 5)", pos="below right", color="ink", r=2.0)
    c.label((2.5, p(2.5)), "p(x)", pos="left", size="footnotesize", color="series1")
    c.label((2.4, r(2.4)), "y = 2x + 1", pos="below right", size="footnotesize", color="series2")
