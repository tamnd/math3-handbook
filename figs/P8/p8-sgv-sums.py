"""P8, Chapter 1, fig:sgv-sums. The norms ||S_n||_p / sqrt n of a sum of n random signs against sqrt p.

The moments are finite sums over the binomial law, for n = 10 and n = 100. The solid curve is the norm of a standard
Gaussian variable, sqrt 2 (Gamma((p + 1)/2)/sqrt pi)^(1/p). The dashed line is sqrt p. The program checks some values,
and that the norms for n = 10 are below those for n = 100 and these below the Gaussian ones for p > 2.
"""

import math

import numpy as np

from mhb.figlib import WIDE, figure


def norm(n, p):
    k = np.arange(n + 1)
    w = np.array([math.comb(n, int(j)) / 2 ** n for j in k])
    return float((w * (np.abs(n - 2 * k) / math.sqrt(n)) ** p).sum() ** (1 / p))


def gauss(p):
    return math.sqrt(2) * math.exp((math.lgamma((p + 1) / 2) - math.log(math.pi) / 2) / p)


assert np.allclose([norm(100, p) for p in (1, 2, 4, 8, 16, 32)], [0.7959, 1, 1.3139, 1.7802, 2.4494, 3.3806], atol=1e-4)
assert math.isclose(gauss(2), 1) and math.isclose(gauss(4), 3 ** 0.25)
ROOTS = [1 + i / 4 for i in range(21)]       # sqrt p from 1 to 6
for r in ROOTS:
    p = r * r
    assert norm(100, p) <= r
    if p > 2.01:
        assert norm(10, p) < norm(100, p) < gauss(p) < r
END = 6.0

ALT = ("Dots for sums of 10 and of 100 random signs against the root of p. The upper dots follow the solid curve of a "
       "Gaussian variable and fall a little behind it on the right. The lower dots flatten earlier. A dashed line "
       "lies above all of them.")


@figure("p8-sgv-sums", size=(WIDE, 2.4), aspect="auto", alt=ALT)
def sums(c):
    c.axes(0.8, END + 0.25, 0, 6.4, xlabel=r"\sqrt{p}", ylabel="", xticks=[1, 2, 3, 4, 5, 6], yticks=[0, 1, 2, 3, 4, 5, 6],
           origin=(0.8, 0), over=0.0, zero="")
    c.curve([(1, 1), (END, END)], color="series3", width=0.9, dash="dashed")
    c.curve([(1 + i / 20, gauss((1 + i / 20) ** 2)) for i in range(101)], color="series2")
    for n, col in ((100, "series1"), (10, "series4")):
        for r in ROOTS:
            c.point((r, norm(n, r * r)), color=col, r=1.5, hollow=n == 10)
    c.label((4.4, 4.4), r"\sqrt{p}", pos="above left", size="footnotesize", color="series3")
    c.label((3.6, gauss(3.6 ** 2)), "Gaussian", pos="above left", math=False, size="footnotesize", color="series2")
    c.label((5.5, norm(100, 5.5 ** 2)), "n = 100", pos="below right", size="footnotesize", color="series1")
    c.label((5.25, norm(10, 5.25 ** 2)), "n = 10", pos="below", size="footnotesize", color="series4", gap=4)
