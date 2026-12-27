"""N24, Chapter 3, fig:hske-modes. The first four eigenfunctions of the kernel min(x, y) on [0, 1]^2.

They are sqrt(2) sin((n - 1/2) pi x). The program checks K e_n = e_n/((n - 1/2)^2 pi^2) at three points with the midpoint
rule, and the number of zeros between 0 and 1.
"""

import math

from mhb.figlib import FULL, figure


def e(n, x):
    return math.sqrt(2) * math.sin((n - 0.5) * math.pi * x)


for _n in range(1, 5):
    for _x in (0.3, 0.7, 1.0):
        _s = sum(min(_x, (j + 0.5) / 2000) * e(_n, (j + 0.5) / 2000) for j in range(2000)) / 2000
        assert abs(_s - e(_n, _x) / ((_n - 0.5) * math.pi) ** 2) < 1e-6
    _v = [e(_n, (i + 0.5) / 1001) for i in range(1001)]
    assert sum(a * b < 0 for a, b in zip(_v, _v[1:])) == _n - 1

ALT = ("Four sine curves on the interval from 0 to 1 that start at 0. They go between -1.41 and 1.41. The first one rises "
       "to its largest value at x = 1. The second, third and fourth have one, two and three zeros between 0 and 1. At "
       "x = 1 the first and the third are at the top, the second and the fourth at the bottom.")


@figure("n24-hske-modes", size=(FULL * 0.72, 2.4), aspect="auto", alt=ALT)
def modes(c):
    c.axes(0, 1.0, -1.5, 1.75, xlabel="x", ylabel="", xticks=[0.5, 1], yticks=[-1, 1], over=0.06)
    for n in range(1, 5):
        c.function(lambda x, n=n: e(n, x), 0, 1, n=200, color=f"series{n}", width=1.2)
    c.label((0.93, e(1, 0.93)), "e_1", pos="above", size="footnotesize", color="series1", gap=3)
    c.label((1 / 3, e(2, 1 / 3)), "e_2", pos="above", size="footnotesize", color="series2", gap=3)
    c.label((0.2, e(3, 0.2)), "e_3", pos="above", size="footnotesize", color="series3", gap=3)
    c.label((1 / 7, e(4, 1 / 7)), "e_4", pos="above", size="footnotesize", color="series4", gap=3)
