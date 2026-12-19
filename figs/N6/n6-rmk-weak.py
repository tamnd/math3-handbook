"""N6, Chapter 12, fig:rmk-weak. The measures mu_n = (1/n)(delta_{1/n} + ... + delta_{n/n}) and their weak convergence
to Lebesgue measure on [0, 1].

Left: the measures mu_4, mu_8 and mu_16 as stems, one row for each n, with a stem of height proportional to 1/n at
each point k/n. Right: on logarithmic axes, the errors |int f dmu_n - int_0^1 f dx| for n = 2^j, j = 2, ..., 10, for
f(x) = x^2 and for f(x) = sin(pi x). For x^2 the error is 1/(2n) + 1/(6n^2), near the line 1/(2n). For sin(pi x) the
sum is cot(pi/(2n))/n and the error is near pi/(6n^2), much smaller: the right end point sum of this f is as good as
the trapezoid rule, since f(0) = f(1).

The program checks both error formulas to 1e-13 and that the x^2 errors lie below the bound L/(2n) = 1/n of
prop:rmk-riemann-sums.
"""

import math

from mhb.figlib import FULL, figure

NS = [2 ** j for j in range(2, 11)]


def rsum(f, n):
    return sum(f(k / n) for k in range(1, n + 1)) / n


E1 = [abs(rsum(lambda x: x * x, n) - 1 / 3) for n in NS]
E2 = [abs(rsum(lambda x: math.sin(math.pi * x), n) - 2 / math.pi) for n in NS]
for n, e1, e2 in zip(NS, E1, E2):
    assert abs(e1 - (1 / (2 * n) + 1 / (6 * n * n))) < 1e-13 and e1 <= 1 / n
    assert abs(e2 - (2 / math.pi - 1 / (n * math.tan(math.pi / (2 * n))))) < 1e-13

ALT = ("Two panels. Left: three rows of stems at the points k/n of the interval from 0 to 1, for n equal to 4, 8 "
       "and 16; the stems are shorter and closer together as n grows. Right: on logarithmic axes, the error of the "
       "sums against n falls along a line of slope minus 1 for x squared and minus 2 for sin of pi x.")


@figure("n6-rmk-weak", size=(FULL, 2.0), panels=2, share=False, aspect="auto", alt=ALT)
def weak(a, b):
    a.axes(0, 1, 0, 3.1, xlabel="x", ylabel="", xticks=[0.5, 1], xticklabels=[r"\tfrac12", "1"], yticks=(),
           over=0.08)
    for row, n in enumerate((16, 8, 4)):
        y0 = row * 1.05
        a.segment((0, y0), (1, y0), color="muted", width=0.4)
        for k in range(1, n + 1):
            a.segment((k / n, y0), (k / n, y0 + 3.2 / n), color="series1", width=0.9)
            a.point((k / n, y0 + 3.2 / n), color="series1", r=1.0)
        a.label((0, y0 + 0.45), rf"\mu_{{{n}}}", pos="left", size="footnotesize")
    a.caption = r"stems of height $\propto 1/n$ at $k/n$"
    lx = [math.log2(n) for n in NS]
    b.axes(1.5, 10, -22, -2, xlabel="n", ylabel="", xticks=[2, 4, 6, 8, 10],
           xticklabels=["4", "16", "64", "256", "1024"], yticks=[-20, -15, -10, -5],
           yticklabels=[r"2^{-20}", r"2^{-15}", r"2^{-10}", r"2^{-5}"], origin=(1.5, -22), over=0.4, zero="")
    b.segment((2, -3), (10, -11), color="muted", width=0.5, dash="dotted")
    b.segment((2, 2 * -2 + math.log2(math.pi / 6)), (10, -20 + math.log2(math.pi / 6)), color="muted",
              width=0.5, dash="dotted")
    for x, e1, e2 in zip(lx, E1, E2):
        b.point((x, math.log2(e1)), color="series1", r=1.6)
        b.point((x, math.log2(e2)), color="series2", r=1.6)
    b.label((10, math.log2(E1[-1])), r"x^2", pos="above left", size="footnotesize")
    b.label((10, math.log2(E2[-1])), r"\sin \pi x", pos="above left", size="footnotesize")
    b.caption = r"$\bigl|\int f \, d\mu_n - \int_0^1 f \, dx\bigr|$"
