"""N24, Chapter 1, fig:volt-weak. The iterated kernels of k(t, s) = 1/sqrt(pi (t - s)).

Here k_n(t, s) = x^(n/2 - 1)/Gamma(n/2) with x = t - s. So k_2 = 1 is the first one that is continuous on the closed
triangle. The program checks k_2 and k_3 against the convolution integral, with the substitution y = x sin(a)^2.
"""

import math

from mhb.figlib import FULL, figure


def k(n, x):
    return x ** (n / 2 - 1) / math.gamma(n / 2)


def convolve(n, x, m=2000):
    """The integral of k_1(x - y) k_n(y) over (0, x), with the midpoint rule in the angle a."""
    d = math.pi / 2 / m
    s = 0
    for i in range(m):
        a = (i + 0.5) * d
        y = x * math.sin(a) ** 2
        s += k(1, x - y) * k(n, y) * 2 * x * math.sin(a) * math.cos(a) * d
    return s


for _x in (0.2, 1.0, 1.7):
    assert abs(convolve(1, _x) - 1) < 1e-9 and abs(k(2, _x) - 1) < 1e-15
    assert abs(convolve(2, _x) - k(3, _x)) < 1e-5
    assert abs(convolve(3, _x) - k(4, _x)) < 1e-5

ALT = ("Four graphs over the difference t minus s from 0 to 2. The first kernel falls from infinity at 0. The second is "
       "the horizontal line at the height 1. The third starts at 0 like a square root, and the fourth is the straight "
       "line with the slope 1.")


@figure("n24-volt-weak", size=(FULL * 0.72, 2.4), aspect="auto", alt=ALT)
def weak(c):
    c.axes(0, 2.15, 0, 2.6, xlabel="t - s", ylabel="", xticks=[1, 2], yticks=[1, 2], over=0.12)
    x0 = 1 / (math.pi * 2.5 ** 2)
    c.function(lambda x: k(1, x), x0, 2, n=400, color="series1", width=1.3)
    c.function(lambda x: k(2, x), 0, 2, n=2, color="series2", width=1.6)
    c.function(lambda x: k(3, x), 0, 2, n=400, color="series3", width=1.2)
    c.function(lambda x: k(4, x), 0, 2, n=2, color="series4", width=1.2)
    c.label((0.13, k(1, 0.13)), "k_1", pos="right", size="footnotesize", color="series1", gap=4)
    c.label((1.75, 1), "k_2", pos="below", size="footnotesize", color="series2", gap=3)
    c.label((1.0, k(3, 1.0)), "k_3", pos="above left", size="footnotesize", color="series3", gap=3)
    c.label((1.85, 1.85), "k_4", pos="above left", size="footnotesize", color="series4", gap=3)
