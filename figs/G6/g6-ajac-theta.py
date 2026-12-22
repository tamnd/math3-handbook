"""G6, Chapter 7, fig:ajac-theta. The absolute value of theta(z, i) on the lines z = s and z = s + i/2.

theta(z, i) = sum_n exp(-pi n^2 + 2 pi i n z) with |n| <= 12. The program checks theta(0, i) = pi^(1/4)/Gamma(3/4), that
the least value on the line z = s is about 0.914 at s = 1/2, and that on the line z = s + i/2 the only zeros for
-0.6 <= s <= 1.6 are s = -1/2, 1/2 and 3/2.
"""

import cmath
import math

import numpy as np

from mhb.figlib import FULL, figure


def theta(z):
    return sum(cmath.exp(-math.pi * n * n + 2j * math.pi * n * z) for n in range(-12, 13))


assert abs(theta(0) - math.pi ** 0.25 / math.gamma(0.75)) < 1e-14
S = np.linspace(-0.6, 1.6, 881)
REAL = [abs(theta(s)) for s in S]
HALF = [abs(theta(s + 0.5j)) for s in S]
assert abs(min(REAL) - abs(theta(0.5))) < 1e-9 and abs(min(REAL) - 0.9136) < 1e-3
assert all(abs(theta(k + 0.5 + 0.5j)) < 1e-13 for k in (-1, 0, 1))
assert all(h > 1e-3 or min(abs(s - k - 0.5) for k in (-1, 0, 1)) < 1e-3 for s, h in zip(S, HALF))

ALT = ("Two graphs over s from minus 0.6 to 1.6. The dashed graph stays between 0.91 and 1.09. The solid graph rises "
       "from 0 at s = one half to a little more than 2 at s = 0 and s = 1, with corners at its zeros at minus one "
       "half, one half and three halves.")


@figure("g6-ajac-theta", size=(FULL * 0.72, 2.1), aspect="auto", alt=ALT)
def plot(c):
    c.axes(-0.6, 1.6, 0, 2.2, xlabel="s", ylabel="", origin=(-0.6, 0), zero="",
           xticks=[-0.5, 0, 0.5, 1, 1.5], yticks=[1, 2],
           xticklabels=[r"-\tfrac12", "0", r"\tfrac12", "1", r"\tfrac32"], over=0.12)
    c.curve(list(zip(S, HALF)), color="accent", width=1.3)
    c.path(list(zip(S, REAL)), color="ink", width=1.1, dash="dashed")
    c.label((0.88, abs(theta(0.88 + 0.5j))), r"|\theta(s + \tfrac{i}{2}, i)|", pos="above left", color="accent",
            size="footnotesize", gap=4)
    c.label((0.5, abs(theta(0.5))), r"|\theta(s, i)|", pos="above", size="footnotesize", gap=5)
    for k in (-1, 0, 1):
        c.point((k + 0.5, 0), r=1.8, color="accent")
