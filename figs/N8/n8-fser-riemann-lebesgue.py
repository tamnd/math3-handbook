"""N8, Chapter 1, fig:fser-riemann-lebesgue. The product f(theta) cos(n theta) for n = 1, 5 and 20.

The function is f(theta) = e^{theta/2} on (-pi, pi), drawn with -f as a dashed envelope. The mean
(1/2 pi) int f(theta) cos(n theta) d theta is (-1)^n (sinh(pi/2)/pi) (1/2)/(1/4 + n^2): -0.2930, -0.01451 and 0.000915
for n = 1, 5 and 20. As n grows the positive and the negative lobes cancel. The program checks the three means by the
midpoint rule with 40000 points.
"""

import math

from mhb.figlib import FULL, figure

PI = math.pi
NS = (1, 5, 20)


def f(t):
    return math.exp(t / 2)


def mean_exact(n):
    return (-1) ** n * math.sinh(PI / 2) / PI * 0.5 / (0.25 + n * n)


K = 40000
for n, want, d in ((1, -0.2930, 4), (5, -0.01451, 5), (20, 0.000915, 6)):
    m = sum(f(-PI + (i + 0.5) * 2 * PI / K) * math.cos(n * (-PI + (i + 0.5) * 2 * PI / K)) for i in range(K)) / K
    assert abs(m - mean_exact(n)) < 1e-8 and round(mean_exact(n), d) == want

ALT = ("Three panels on the interval from -pi to pi, for n = 1, 5 and 20. Each shows the curve e^(theta/2) cos(n theta) "
       "between the dashed envelopes e^(theta/2) and -e^(theta/2). For n = 1 the curve makes one slow swing and its "
       "mean is -0.2930; for n = 5 and n = 20 it oscillates faster, the lobes above and below cancel, and the means "
       "are -0.01451 and 0.000915.")


@figure("n8-fser-riemann-lebesgue", size=(FULL * 0.95, 1.7), panels=3, share=False, aspect="auto", alt=ALT)
def riemann_lebesgue(*cs):
    for c, n, mean in zip(cs, NS, ("-0.2930", "-0.01451", "0.000915")):
        c.axes(-PI - 0.1, PI + 0.4, -5.2, 5.2, xlabel=r"\theta", ylabel="", xticks=[-PI, PI],
               xticklabels=[r"-\pi", r"\pi"], yticks=[], over=0.75, zero="")
        c.function(f, -PI, PI, n=200, color="muted", width=0.6, dash="dashed")
        c.function(lambda t: -f(t), -PI, PI, n=200, color="muted", width=0.6, dash="dashed")
        c.function(lambda t, n=n: f(t) * math.cos(n * t), -PI, PI, n=60 * n + 200, color="series1", width=0.8)
        c.caption = f"$n = {n}$, mean ${mean}$"
