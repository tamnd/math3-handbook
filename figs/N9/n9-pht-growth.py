"""N9, Chapter 5, fig:pht-growth. The bound exp(x^2/4) and the comparison function mu Phi_S(x, 0) with S = 1/2, n = 1.

Phi_S(x, 0) = S^(-1/2) exp(x^2/(4S)) = sqrt(2) exp(x^2/2). The curves cross where x^2/4 = -log(mu sqrt 2). The program
checks the crossings, and that they move outward when mu falls.
"""

import math

from mhb.figlib import WIDE, figure

S, MUS = 0.5, (0.1, 0.01, 0.001)
L10 = math.log(10)


def bound(x):
    return x * x / 4 / L10


def barrier(mu):
    return lambda x: (math.log(mu) - 0.5 * math.log(S) + x * x / (4 * S)) / L10


CROSS = [math.sqrt(-4 * math.log(mu * math.sqrt(2))) for mu in MUS]
for mu, x in zip(MUS, CROSS):
    assert abs(bound(x) - barrier(mu)(x)) < 1e-12
assert CROSS == sorted(CROSS)

ALT = ("Logarithmic plot over x from 0 to 6.6. The dashed curve starts at 1 and rises. Three solid curves of one shape start at "
       "0.14, 0.014 and 0.0014, rise faster, and cross the dashed curve at x = 2.8, 4.1 and 5.1.")


@figure("n9-pht-growth", size=(WIDE * 0.95, 2.4), aspect="auto", alt=ALT)
def growth(c):
    c.axes(0, 6.6, -3, 6, xlabel="x", ylabel="", xticks=[2, 4, 6], xticklabels=["", "", ""], yticks=[-2, 2, 4, 6],
           yticklabels=["10^{-2}", "10^2", "10^4", "10^6"], over=0.3, zero="")
    c.label((0, 0), "1", pos="left", size="footnotesize", gap=2.6)
    for x in (2, 4, 6):
        c.label((x, 0), str(x), pos="below", size="footnotesize", gap=2.6, halo=True)
    names = {0.1: r"\mu = 0.1", 0.01: "0.01", 0.001: "0.001"}
    c.function(bound, 0, 6.6, n=300, color="ink", width=1.0, dash="dashed")
    for mu, x, col in zip(MUS, CROSS, ("series2", "series1", "series3")):
        end = min(6.6, math.sqrt(2 * (6 * L10 - math.log(mu * math.sqrt(2)))))
        c.function(barrier(mu), 0, end, n=300, color=col, width=1.0)
        c.point((x, bound(x)), color=col, r=1.6)
        c.label((end, barrier(mu)(end)), names[mu], pos={0.1: "above left", 0.01: "above", 0.001: "above right"}[mu], size="scriptsize", color=col, gap=3)
    c.label((6.1, bound(6.1)), r"e^{x^2/4}", pos="below right", size="footnotesize", gap=2)
