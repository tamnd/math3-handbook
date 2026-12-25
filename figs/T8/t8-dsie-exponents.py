"""T8, Chapter 7, fig:dsie-exponents. The exponents of Liouville, Thue, Siegel, Dyson and Roth against the degree.

The program computes Siegel's minimum over the integers s from 0 to n - 1 and checks the values of the text.
"""

from fractions import Fraction
from math import sqrt

from mhb.figlib import figure

NS = range(2, 11)


def siegel(n):
    return min(Fraction(n, s + 1) + s for s in range(n))


ROWS = [
    ("Liouville", lambda n: n, "series1", "solid"),
    ("Thue", lambda n: n / 2 + 1, "series2", "solid"),
    ("Siegel", lambda n: float(siegel(n)), "series3", "dashed"),
    ("Dyson", lambda n: sqrt(2 * n), "series4", "solid"),
    ("Roth", lambda n: 2, "series5", "solid"),
]
assert [siegel(n) for n in (3, 7)] == [Fraction(5, 2), Fraction(13, 3)]
assert all((siegel(n) == Fraction(n, 2) + 1) == (n <= 6) for n in range(3, 11))
assert len({f(2) for _, f, _, _ in ROWS}) == 1

ALT = ("Five sequences of points for the degrees n = 2 to 10, joined by lines. Liouville's exponent n rises fastest. "
       "Thue's n/2 + 1 rises with half the slope. Siegel's exponent, dashed, is equal to Thue's up to n = 6 and lies "
       "below it from n = 7 on. Dyson's square root of 2n grows slower. Roth's exponent is the constant 2. All five "
       "start at 2 for n = 2.")


@figure("t8-dsie-exponents", size=(4.5, 3.0), aspect="auto", alt=ALT)
def plot(c):
    c.view(0.8, 12.6, -0.9, 11.3)
    c.axes(1, 10.4, 0, 10.4, xlabel="n", ylabel="", xticks=[2, 4, 6, 8, 10], yticks=[2, 4, 6, 8, 10], over=0.3)
    for name, f, color, dash in ROWS:
        pts = [(n, f(n)) for n in NS]
        c.path(pts, color=color, width=0.9, dash=dash)
        for p in pts:
            c.point(p, color=color, r=1.4)
    c.label((10.15, 10), r"\text{Liouville}", pos="right", color="series1", size="footnotesize")
    c.label((10.15, 6.25), r"\text{Thue}", pos="right", color="series2", size="footnotesize")
    c.label((10.15, 5.45), r"\text{Siegel}", pos="right", color="series3", size="footnotesize")
    c.label((10.15, sqrt(20)), r"\text{Dyson}", pos="right", color="series4", size="footnotesize")
    c.label((10.15, 2), r"\text{Roth}", pos="right", color="series5", size="footnotesize")
