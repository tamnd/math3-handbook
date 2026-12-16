"""N5, Chapter 8, fig:harm-mean-value.

The values u(a + e^{it}), 0 <= t <= 2 pi, of u = e^x cos y on the unit circle about a = 0.5 + 0.3i, and the value
u(a) = e^{0.5} cos 0.3 = 1.575 at the centre.

The method: the program checks that the trapezoid mean of the curve equals u(a), and the rounded value 1.575.
"""

import math

from mhb.figlib import HALF, figure

AX, AY = 0.5, 0.3


def g(t):
    return math.exp(AX + math.cos(t)) * math.cos(AY + math.sin(t))


UA = math.exp(AX) * math.cos(AY)
N = 400
MEAN = sum(g(2 * math.pi * k / N) for k in range(N)) / N
assert abs(MEAN - UA) < 1e-12
assert round(UA, 3) == 1.575
HI = max(g(2 * math.pi * k / N) for k in range(N))
LO = min(g(2 * math.pi * k / N) for k in range(N))
assert HI < 4.5 and 0.3 < LO < 0.5
ALT = ("A graph over t from 0 to 2 pi. A wave starts near 4.3 at t = 0, falls to about 0.4 before t = pi, and rises "
       "again to 4.3. A horizontal dashed line at height 1.575 marks the value at the centre.")


@figure("n5-harm-mean-value", size=(HALF, 2.0), aspect="auto", alt=ALT)
def mean_value(a):
    a.view(-0.6, 7.0, -0.5, 5.2)
    a.axes(0, 6.6, 0, 4.8, xlabel="t", ylabel="", xticks=[math.pi, 2 * math.pi],
           xticklabels=[r"\pi", r"2\pi"], yticks=[1, 2, 3, 4], over=0.25)
    a.region([(0, UA)] + [(t, g(t)) for t in [2 * math.pi * k / 200 for k in range(201)]] + [(2 * math.pi, UA)],
             color="series1", k=0.85)
    a.function(g, 0, 2 * math.pi, n=300, color="series1", width=0.9)
    a.segment((0, UA), (2 * math.pi, UA), color="ink", width=0.7, dash="dashed")
    a.label((2 * math.pi, UA), "u(a)", pos="right", size="scriptsize")
