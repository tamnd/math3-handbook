"""D15, Chapter 2, fig:bins-chernoff. For 100 fair coins, the exact tail P(X >= a) for a = 51, ..., 100 against the
bound of thm:bins-chernoff, the form exp(-delta^2 mu/3) of cor:bins-chernoff-forms and the bound exp(-2(a - 50)^2/100)
of thm:hoeffding, all as log10 values.

The program computes the exact tails with fractions and checks that every bound is above the exact tail at every a,
that the bound of the theorem is below the form with delta^2/3, and the values at a = 75: the exact tail 2.818e-7,
the theorem 4.472e-3, the form 1.550e-2 and Hoeffding 3.727e-6.
"""

import math
from fractions import Fraction

from mhb.figlib import figure, style

N, MU = 100, 50
PMF = [Fraction(math.comb(N, k), 2 ** N) for k in range(N + 1)]
TAIL = [float(sum(PMF[a:])) for a in range(N + 1)]


def thm(a):
    d = a / MU - 1
    return MU * (d - (1 + d) * math.log1p(d))


def form(a):
    d = a / MU - 1
    return -d * d * MU / 3


def hoef(a):
    return -2 * (a - MU) ** 2 / N


AS = list(range(51, N + 1))
for a in AS:
    e = math.log(TAIL[a])
    assert e <= thm(a) + 1e-12 and e <= form(a) + 1e-12 and e <= hoef(a) + 1e-12
    assert thm(a) <= form(a) + 1e-12
assert math.isclose(TAIL[75], 2.818e-7, rel_tol=1e-3)
assert math.isclose(math.exp(thm(75)), 4.472e-3, rel_tol=1e-3)
assert math.isclose(math.exp(form(75)), 1.550e-2, rel_tol=1e-3)
assert math.isclose(math.exp(hoef(75)), 3.727e-6, rel_tol=1e-3)
L10 = math.log(10)
SER = [("exact", lambda a: math.log10(TAIL[a]), "ink", "solid"), ("thm", lambda a: thm(a) / L10, "series1", "dashed"),
       ("form", lambda a: form(a) / L10, "series2", "dotted"), ("hoef", lambda a: hoef(a) / L10, "series3", "dash dot")]
assert min(f(a) for _, f, _, _ in SER for a in AS) > -31

ALT = ("A plot of log10 of tail probabilities against the number a of heads from 50 to 100, for 100 fair coins. "
       "The solid curve of the exact tail falls fastest, to about minus 30 at 100 heads. The dash dot Hoeffding "
       "curve falls to about minus 22. The dashed curve of the Chernoff bound falls to about minus 8.4, and the "
       "dotted curve of the form with delta squared over 3 lies just above it and ends near minus 7.2. A thin "
       "vertical line marks 75 heads. A legend in the lower left names the four curves.")

LEG = [(r"\mathbb{P}(X \ge a)", "ink", "solid"), (r"\bigl(e^{\delta}(1+\delta)^{-1-\delta}\bigr)^{\mu}", "series1", "dashed"),
       (r"e^{-\delta^2\mu/3}", "series2", "dotted"), (r"e^{-2(a-50)^2/100}", "series3", "dash dot")]


@figure("d15-bins-chernoff", size=(4.6, 3.0), aspect="auto", alt=ALT)
def draw(c):
    c.axes(50, 100, -32, 0, xlabel="a", ylabel="", xticks=[50, 60, 70, 75, 80, 90, 100],
           xticklabels=["50", "60", "70", "75", "80", "90", "100"], yticks=[-30, -20, -10, 0],
           yticklabels=["10^{-30}", "10^{-20}", "10^{-10}", "1"], over=2, origin=(50, -32), zero="")
    c.segment((75, -32), (75, 0), color="light", width=style.CTRL)
    for _, f, col, dash in SER:
        c.curve([(a, f(a)) for a in AS], color=col, width=style.CURVE, dash=dash)
    for j, (name, col, dash) in enumerate(LEG):
        y = -18 - 3.2 * j
        c.segment((53, y), (58, y), color=col, width=style.CURVE, dash=dash)
        c.label((59, y), name, pos="right", size="footnotesize", gap=1.0)
