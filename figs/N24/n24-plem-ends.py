"""N24, Chapter 6, fig:plem-ends. The growth of the Cauchy integral near the end 1 of the segment from -1 to 1.

For the density 1 the modulus at z = 1 + iy is |log((z - 1)/(z + 1))| / (2 pi). For the density 1/sqrt(1 - t^2) it is
1/(2 |z^2 - 1|^(1/2)). The program checks both with sums, the second one at the nodes of Chebyshev.
"""

import cmath
import math

from mhb.figlib import FULL, figure


def one(y):
    return abs(cmath.log(1j * y / (2 + 1j * y))) / (2 * math.pi)


def root(y):
    return 0.5 / math.sqrt(abs(1j * y * (2 + 1j * y)))


for _y in (0.05, 0.3, 1.0):
    _z, _n = complex(1, _y), 4000
    _a = sum(2 / _n / (-1 + (2 * i + 1) / _n - _z) for i in range(_n))
    _b = sum(math.pi / _n / (math.cos(math.pi * (i + 0.5) / _n) - _z) for i in range(_n))
    assert abs(abs(_a) / (2 * math.pi) - one(_y)) < 1e-4 and abs(abs(_b) / (2 * math.pi) - root(_y)) < 1e-9
_slope = math.log10(root(1e-5) / root(1e-6))
assert abs(_slope + 0.5) < 1e-5

ALT = ("Two curves over the distance y from 10 to the power minus 6 to 1, with logarithmic scales on both axes. The curve of "
       "the density with the square root is almost a straight line and falls from about 350 to 0.33. The curve of the density "
       "1 falls slowly from 2.3 to about 0.2.")


@figure("n24-plem-ends", size=(FULL * 0.72, 2.4), aspect="auto", alt=ALT)
def ends(c):
    c.axes(-6, 0.1, -1, 3, xlabel="y", ylabel="", xticks=[-6, -4, -2, 0], yticks=[-1, 0, 1, 2, 3],
           xticklabels=["10^{-6}", "10^{-4}", "10^{-2}", "1"], yticklabels=["0.1", "1", "10", "100", "1000"],
           origin=(-6, -1), zero="", over=0.2)
    c.function(lambda x: math.log10(root(10 ** x)), -6, 0, n=120, color="series1", width=1.3)
    c.function(lambda x: math.log10(one(10 ** x)), -6, 0, n=120, color="series2", width=1.3)
    c.label((-3.2, math.log10(root(10 ** -3.2))), r"\frac{1}{\sqrt{1 - t^2}}", pos="above right", size="footnotesize",
            color="series1", gap=4)
    c.label((-3.4, math.log10(one(10 ** -3.4))), "1", pos="below", size="footnotesize", color="series2", gap=5)
