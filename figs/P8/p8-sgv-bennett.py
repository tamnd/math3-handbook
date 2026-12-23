"""P8, Chapter 1, fig:sgv-bennett. The tail of a Poisson variable with the bounds of Bennett and Bernstein.

Panel (a): the mean 100, k from 100 to 200, with the Gaussian tail of the same variance. Panel (b): the mean 1, k from
1 to 16. The tails are sums of the Poisson law, Bennett's bound is exp(-m h(k/m - 1)) with h(u) = (1 + u) log(1 + u)
- u, and Bernstein's bound is exp(-t^2/(2(m + t/3))) with t = k - m. The program checks the values of the text.
"""

import math

from mhb.figlib import FULL, figure


def tail(m, k):
    return math.fsum(math.exp(j * math.log(m) - m - math.lgamma(j + 1)) for j in range(k, k + 300))


def bennett(m, k):
    u = k / m - 1
    return math.exp(-m * ((1 + u) * math.log1p(u) - u))


def bernstein(m, k):
    t = k - m
    return math.exp(-t * t / (2 * (m + t / 3)))


def gauss(t):
    return math.erfc(t / math.sqrt(2)) / 2


assert math.isclose(tail(100, 150), 1.884e-6, rel_tol=1e-3) and math.isclose(gauss(5), 2.87e-7, rel_tol=2e-3)
assert math.isclose(bennett(100, 150), 2.000e-5, rel_tol=1e-3)
assert math.isclose(bernstein(100, 150), 2.223e-5, rel_tol=1e-3)
assert math.isclose(tail(1, 10), 1.114e-7, rel_tol=1e-3) and math.isclose(bennett(1, 10), 8.10e-7, rel_tol=1e-3)
assert math.isclose(bernstein(1, 10), 4.01e-5, rel_tol=1e-3)
assert all(tail(m, k) <= bennett(m, k) <= bernstein(m, k) for m, top in ((100, 200), (1, 16))
           for k in range(m, top + 1))
LOA, LOB = -20, -16

ALT = ("Two panels on a logarithmic scale. (a) For the mean 100 the two bounds are close together above the dots of the "
       "exact tail, and the dotted Gaussian tail falls below the dots. (b) For the mean 1 the solid curve of Bennett "
       "follows the dots, and the dashed curve of Bernstein is far above on the right.")


@figure("p8-sgv-bennett", size=(FULL, 2.3), panels=2, share=False, aspect="auto", alt=ALT)
def rare(a, b):
    a.axes(100, 206, LOA, 1.5, xlabel="k", ylabel="", xticks=[100, 125, 150, 175, 200], yticks=[-20, -15, -10, -5, 0],
           yticklabels=["10^{-20}", "10^{-15}", "10^{-10}", "10^{-5}", "1"], origin=(100, LOA), over=0.0, zero="")
    b.axes(1, 16.9, LOB, 1.2, xlabel="k", ylabel="", xticks=[1, 4, 8, 12, 16], yticks=[-15, -10, -5, 0],
           yticklabels=["10^{-15}", "10^{-10}", "10^{-5}", "1"], origin=(1, LOB), over=0.0, zero="")
    for c, m, top, step in ((a, 100, 200, 5), (b, 1, 16, 1)):
        ks = [m + (top - m) * i / 100 for i in range(101)]
        c.curve([(k, math.log10(bernstein(m, k))) for k in ks], color="series3", width=0.9, dash="dashed")
        c.curve([(k, math.log10(bennett(m, k))) for k in ks], color="series1")
        for k in range(m, top + 1, step):
            c.point((k, math.log10(tail(m, k))), color="series2", r=1.4)
    a.curve([(k, math.log10(gauss((k - 100) / 10))) for k in range(100, 200) if gauss((k - 100) / 10) > 10 ** LOA],
            color="series4", width=0.9, dash="dotted")
    a.label((165, math.log10(gauss(6.5))), "Gaussian", pos="below left", math=False, size="footnotesize",
            color="series4")
    a.caption = "the mean $100$"
    b.label((11, math.log10(bernstein(1, 11))), "Bernstein", pos="above right", math=False, size="footnotesize",
            color="series3", gap=3)
    b.label((9, math.log10(tail(1, 9))), "exact tail", pos="below left", math=False, size="footnotesize",
            color="series2")
    b.caption = "the mean $1$"
