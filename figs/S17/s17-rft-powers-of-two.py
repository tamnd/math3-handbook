"""S17, Chapter 8, fig:rft-powers-of-two (05-rft-interpolate.md).

The interpolating polynomial of degree at most 4 through (n, 2^n) for n = 0, 1, 2, 3, 4 is
p(x) = (x^4 - 2x^3 + 11x^2 + 14x + 24)/24. At 5 it gives 31, not 2^5 = 32.
"""
from fractions import Fraction as Fr

from mhb.figlib import WIDE, figure

p = lambda x: (x**4 - 2 * x**3 + 11 * x**2 + 14 * x + 24) / 24
for t in range(5):
    assert p(Fr(t)) == 2**t
assert p(Fr(5)) == 31


@figure("s17-rft-powers-of-two", size=(WIDE, 2.8), aspect="auto", alt="Points at the heights 1, 2, 4, 8, 16 over the numbers 0 to 4, and a curve through them. Over 5 the curve reaches 31, marked, while the next power of 2, 32, is marked as a hollow point a little higher.")
def two(c):
    c.axes(-0.5, 5.8, -2, 35, xticks=[1, 2, 3, 4, 5], yticks=[8, 16, 24, 32], grid=True)
    c.function(p, -0.3, 5.15, color="series1", ymax=35)
    for t in range(5):
        c.point((t, 2**t), color="ink", r=2.0)
    c.point((5, 31), color="series1", r=2.2)
    c.label((5, 31), "31", pos="below right", size="footnotesize", color="series1")
    c.point((5, 32), color="ink", hollow=True, r=2.2)
    c.label((5, 32), "32 = 2^5", pos="left", size="footnotesize")
