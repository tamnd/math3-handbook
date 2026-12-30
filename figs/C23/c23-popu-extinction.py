"""C23, Chapter 1, fig:popu-extinction. The probability p(t)^10 that ten colonists have no descendants left at the
time t, in the linear birth-death process, for three pairs of rates (lambda, mu).

The program uses p(t) = mu (e^{(lambda-mu)t} - 1) / (lambda e^{(lambda-mu)t} - mu) and p(t) = lambda t/(1 + lambda t)
for lambda = mu, and checks the limit (1/1.2)^10 = 0.1615 and the values of the text.
"""

import math

from mhb.figlib import FULL, figure


def p(lam, mu, t):
    if lam == mu:
        return lam * t / (1 + lam * t)
    e = math.exp((lam - mu) * t)
    return mu * (e - 1) / (lam * e - mu)


LIMIT = (1 / 1.2) ** 10
assert abs(LIMIT - 0.1615) < 5e-5 and abs(p(1.2, 1, 10) ** 10 - 0.1248) < 5e-5
assert abs(p(1, 1, 20) ** 10 - 0.6139) < 5e-5 and p(1.2, 1, 40) ** 10 < LIMIT
TS = [k / 10 for k in range(0, 401)]
CASES = (((1.2, 1), "series1", "\\lambda = 1.2,\\ \\mu = 1"), ((1, 1), "series2", "\\lambda = \\mu = 1"),
         ((1, 1.2), "series3", "\\lambda = 1,\\ \\mu = 1.2"))

ALT = ("Three rising curves against time from 0 to 40, all starting at 0. The curve for lambda = 1 and mu = 1.2 "
       "climbs fastest towards 1. The curve for lambda = mu = 1 climbs towards 1 more slowly. The curve for "
       "lambda = 1.2 and mu = 1 levels off at the dashed line 0.1615.")


@figure("c23-popu-extinction", size=(0.8 * FULL, 2.3), aspect="auto", alt=ALT)
def extinction(c):
    c.axes(0, 40, 0, 1, xlabel="t", ylabel="p(t)^{10}", xticks=[10, 20, 30, 40], yticks=[0.5, 1], over=0.1)
    c.segment((0, LIMIT), (40, LIMIT), color="muted", dash="dashed")
    c.label((40, LIMIT), "0.1615", pos="above left", size="footnotesize", color="muted")
    for (lam, mu), col, name in CASES:
        c.curve([(t, p(lam, mu, t) ** 10) for t in TS], color=col)
    c.label((30, p(1, 1.2, 30) ** 10), CASES[2][2], pos="above", size="footnotesize", color="series3")
    c.label((28, p(1, 1, 28) ** 10), CASES[1][2], pos="below right", size="footnotesize", color="series2")
    c.label((22, p(1.2, 1, 22) ** 10), CASES[0][2], pos="above", size="footnotesize", color="series1")
