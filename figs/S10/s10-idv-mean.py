"""S10, Chapter 6, fig:idv-mean. The lowest temperatures of five days, -6, -2, 1, -4 and -4, as dots on a number
line. Their sum is -15 and their mean is -15 / 5 = -3, marked by a triangle under the line."""

from fractions import Fraction

from mhb.figlib import FULL, figure
from _s10 import signed_line

U = 0.45
TEMPS = [-6, -2, 1, -4, -4]


@figure("s10-idv-mean", size=(FULL, 1.6), alt="A number line from -7 to 2. Dots at -6, -2 and 1, and two dots stacked at -4. A triangle under the line points at -3 and is marked mean.")
def mean(c):
    X = signed_line(c, -7, 2, unit=U)
    seen = {}
    for t in TEMPS:
        k = seen.get(t, 0)
        seen[t] = k + 1
        c.point((X(t), 0.2 + 0.24 * k), color="accent", r=2.6)
    m = Fraction(sum(TEMPS), len(TEMPS))
    assert sum(TEMPS) == -15 and m == -3
    x = X(m)
    c.polygon([(x, -0.42), (x - 0.13, -0.62), (x + 0.13, -0.62)], fill="ink", color="ink", width=0.3)
    c.text((x, -0.66), "mean", pos="below", size="footnotesize")
