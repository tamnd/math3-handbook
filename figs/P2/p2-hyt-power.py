"""P2, Chapter 6, fig:hyt-power (01-hyt-logic.md). Power functions of the one-sided z test for n = 10, 40 and 160.

The test rejects H0: mu <= mu0 when sqrt(n)(xbar - mu0)/sigma > 1.645. Its power at the effect d = (mu - mu0)/sigma is
Phi(sqrt(n) d - 1.645) (prop:hyt-power-normal). The program asserts the powers 0.475 (n = 10) and 0.935 (n = 40) at
d = 0.5 and the size 0.05 at d = 0.
"""

import math

from mhb.figlib import FULL, figure, style

Z = 1.6448536


def Phi(x):
    return 0.5 * (1 + math.erf(x / math.sqrt(2)))


def power(d, n):
    return Phi(math.sqrt(n) * d - Z)


assert round(power(0.5, 10), 3) == 0.475 and round(power(0.5, 40), 3) == 0.935
assert abs(power(0, 160) - 0.05) < 1e-6

ALT = ("Three S-shaped curves of power against the effect d from -0.5 to 1.5. All pass through 0.05 at d = 0. The "
       "curve for n = 160 is the steepest and reaches 1 near d = 0.4; the curve for n = 10 rises slowly and reaches "
       "about 0.94 at d = 1.")


@figure("p2-hyt-power", size=(FULL, 2.2), aspect="auto", alt=ALT)
def power_fig(a):
    a.axes(-0.5, 1.5, 0, 1, xlabel="d", ylabel="", xticks=[-0.5, 0, 0.5, 1, 1.5], yticks=[0.05, 0.5, 1],
           origin=(-0.5, 0), zero="", over=0.06)
    a.segment((-0.5, 0.05), (1.5, 0.05), color="muted", width=style.CONSTR, dash="dashed")
    for i, n in enumerate((10, 40, 160)):
        col = f"series{i + 1}"
        a.function(lambda d, n=n: power(d, n), -0.5, 1.5, n=300, color=col, width=style.CURVE,
                   dash=style.SERIES_DASH[i])
        y = 0.62 - 0.14 * i
        a.segment((0.95, y), (1.08, y), color=col, width=style.CURVE, dash=style.SERIES_DASH[i])
        a.label((1.1, y), f"n = {n}", pos="right", size="footnotesize", color=col)
