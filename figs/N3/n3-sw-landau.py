"""N3, Chapter 14, fig:sw-landau.

The Landau kernels Q_n(t) = c_n (1 - t^2)^n on [-1, 1] for n = 2, 8, 32, where 1/c_n = 2 * 4^n (n!)^2 / (2n + 1)!
makes the integral 1.

The method: the program computes c_n from the closed form, checks it against a midpoint sum of the integral, and
checks the peaks 0.9375, 1.6692, 3.2288 and the bound c_n < sqrt(n).
"""

import math

from mhb.figlib import FULL, figure


def c(n):
    return math.factorial(2 * n + 1) / (2 * 4 ** n * math.factorial(n) ** 2)


NS = (2, 8, 32)
for n in NS:
    m = 20000
    s = sum((1 - (-1 + (j + 0.5) * 2 / m) ** 2) ** n for j in range(m)) * 2 / m
    assert abs(c(n) * s - 1) < 1e-6 and c(n) < math.sqrt(n)
assert [round(c(n), 4) for n in NS] == [0.9375, 1.6692, 3.2288]
ALT = ("Three bell-shaped curves on [-1, 1], all symmetric about 0. The lowest and widest has its peak near 0.94, the "
       "middle one near 1.67 and the tallest and narrowest near 3.23. Each encloses the area 1.")


def halo_axes(c, *args, **kw):
    """Draw the axes and put a halo under each tick label, because the curves cross them."""
    n0 = len(c.items)
    c.axes(*args, **kw)
    for it in c.items[n0:]:
        if it["kind"] == "label":
            it["halo"] = True


@figure("n3-sw-landau", size=(FULL * 0.85, 2.3), aspect="auto", alt=ALT)
def landau(a):
    halo_axes(a, -1.1, 1.1, 0, 3.5, xlabel="t", ylabel="", xticks=[-1, 0, 1], yticks=[1, 2, 3],
                 xticklabels=["-1", "0", "1"], yticklabels=["1", "2", "3"])
    for n, col in zip(NS, ("series1", "series2", "series3")):
        a.function(lambda t, n=n: c(n) * (1 - t * t) ** n, -1, 1, n=400, color=col, width=1.0)
    a.label((-0.62, c(2) * (1 - 0.62 ** 2) ** 2), "Q_2", pos="above left", size="footnotesize", color="series1")
    a.label((-0.22, c(8) * (1 - 0.0484) ** 8), "Q_8", pos="left", size="footnotesize", color="series2")
    a.label((0.1, c(32) * (1 - 0.01) ** 32), "Q_{32}", pos="right", size="footnotesize", color="series3")
