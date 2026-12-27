"""P7, Chapter 11, fig:brvm-coin. The posterior density for the uniform prior and 30 percent heads in n tosses, which is the
density of Beta(0.3 n + 1, 0.7 n + 1), and the density of N(0.3, 0.21/n), for n = 10, 100 and 1000. The program checks both
by a sum and compares their distance with the table of Section 11.1.
"""

import math

from mhb.figlib import FULL, figure

P = 0.3


def posterior(n):
    a, b = P * n + 1, (1 - P) * n + 1
    c = math.lgamma(a + b) - math.lgamma(a) - math.lgamma(b)
    return lambda x: math.exp(c + (a - 1) * math.log(x) + (b - 1) * math.log1p(-x)) if 0 < x < 1 else 0.0


def normal(n):
    s = math.sqrt(P * (1 - P) / n)
    return lambda x: math.exp(-((x - P) / s) ** 2 / 2) / (s * math.sqrt(2 * math.pi))


for n, want in ((10, 0.0843), (100, 0.0243), (1000, 0.0074)):
    f, g, m = posterior(n), normal(n), 40000
    xs = [-1 + 3 * (i + 0.5) / m for i in range(m)]
    assert abs(sum(map(f, xs)) * 3 / m - 1) < 1e-5 and abs(sum(map(g, xs)) * 3 / m - 1) < 1e-5
    assert abs(sum(abs(f(x) - g(x)) for x in xs) * 1.5 / m - want) < 5.1e-5

ALT = ("Three panels with a solid and a dashed bell curve near 0.3. (a) For ten tosses the solid curve is skew and its mass lies a little "
       "to the right of the dashed one. (b) For 100 tosses the two curves nearly agree. (c) For 1000 tosses no difference can be seen.")


@figure("p7-brvm-coin", size=(FULL, 1.8), panels=3, share=False, aspect="auto", alt=ALT)
def coin(a, b, c):
    for p, n, x0, x1, top, xt, yt in ((a, 10, 0, 0.9, 3, [0.3, 0.6, 0.9], [1, 2, 3]),
                                      (b, 100, 0.1, 0.5, 9, [0.1, 0.3, 0.5], [3, 6, 9]),
                                      (c, 1000, 0.24, 0.36, 28, [0.24, 0.3, 0.36], [10, 20])):
        f, g = posterior(n), normal(n)
        assert max(f(x0 + (x1 - x0) * i / 500) for i in range(1, 500)) < top * 1.02
        p.axes(x0, x1, 0, 1.08 * top, xlabel="\\theta", ylabel="", xticks=xt, yticks=yt, over=0.07 * (x1 - x0), zero="", origin=(x0, 0))
        xs = [x0 + (x1 - x0) * i / 120 for i in range(121)]
        p.curve([(x, f(x)) for x in xs])
        p.curve([(x, g(x)) for x in xs], color="ink", dash="dashed", width=0.9)
        p.caption = f"$n = {n}$"
