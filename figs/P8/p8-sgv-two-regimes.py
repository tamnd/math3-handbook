"""P8, Chapter 1, fig:sgv-two-regimes. The two regimes of Bernstein's inequality.

Panel (a): the exponent min(t^2/4, t/2) for V = M = 1, a parabola up to t = 2 and then a line. Panel (b): the tail
P(Y >= 100 + t) of the chi-squared law with 100 degrees of freedom, which is a finite Poisson sum, the Gaussian tail
with the variance 200, and the bound exp(-min(t^2/800, t/8)). The program checks the values of the text at 10 and 100.
"""

import math

from mhb.figlib import FULL, figure


def tail(t):
    """P(Y >= 100 + t): a Poisson variable with the mean (100 + t)/2 is at most 49."""
    m = (100 + t) / 2
    return sum(math.exp(j * math.log(m) - m - math.lgamma(j + 1)) for j in range(50))


def gauss(t):
    return math.erfc(t / math.sqrt(400)) / 2


def exponent(t):
    return min(t * t / 800, t / 8)


assert math.isclose(tail(10), 0.2322, rel_tol=1e-3) and math.isclose(gauss(10), 0.2398, rel_tol=1e-3)
assert math.isclose(tail(100), 1.18e-8, rel_tol=5e-3) and math.isclose(gauss(100), 7.7e-13, rel_tol=1e-2)
assert all(tail(t) <= math.exp(-exponent(t)) for t in range(1, 151))
LO = -16

ALT = ("Two panels. (a) A parabola that goes over into a straight line at t = 2; the rest of the parabola and of the "
       "line is dashed. (b) On a logarithmic scale the dots of the chi-squared tail leave the dashed Gaussian tail and "
       "fall more slowly; the solid bound is above them.")


@figure("p8-sgv-two-regimes", size=(FULL, 2.2), panels=2, share=False, aspect="auto", alt=ALT)
def regimes(a, b):
    a.axes(0, 5.3, 0, 3.3, xlabel="t", ylabel="", xticks=[1, 2, 3, 4, 5], yticks=[1, 2, 3], origin=(0, 0), over=0.0,
           zero="0")
    end = math.sqrt(12)
    a.curve([(0, 0), (2, 1)], color="series2", width=0.8, dash="dashed")
    a.curve([(2 + (end - 2) * i / 40, (2 + (end - 2) * i / 40) ** 2 / 4) for i in range(41)], color="series3", width=0.8,
            dash="dashed")
    a.curve([(i / 20, (i / 20) ** 2 / 4) for i in range(41)] + [(5, 2.5)], color="series1")
    a.point((2, 1), color="series1", r=1.7)
    a.label((3, 2.25), r"t^2/(4V)", pos="left", size="footnotesize", color="series3", gap=4)
    a.label((4, 2), r"t/(2M)", pos="below right", size="footnotesize", color="series2")
    a.caption = r"the exponent for $V = M = 1$"
    b.axes(0, 158, LO, 1.2, xlabel="t", ylabel="", xticks=[50, 100, 150], yticks=[-15, -10, -5, 0],
           yticklabels=["10^{-15}", "10^{-10}", "10^{-5}", "1"], origin=(0, LO), over=0.0, zero="")
    b.curve([(t, -exponent(t) / math.log(10)) for t in range(0, 151, 2)], color="series1")
    b.curve([(t, math.log10(gauss(t))) for t in range(0, 151) if gauss(t) > 10 ** LO], color="series2", width=0.9,
            dash="dashed")
    for t in range(0, 151, 10):
        b.point((t, math.log10(tail(t))), color="series3", r=1.5)
    b.label((90, math.log10(gauss(90))), "Gaussian", pos="below left", math=False, size="footnotesize", color="series2")
    b.label((108, -exponent(108) / math.log(10)), "bound", pos="above right", math=False, size="footnotesize",
            color="series1", gap=4)
    b.caption = r"the tail $\mathbb{P}(Y \ge 100 + t)$"
