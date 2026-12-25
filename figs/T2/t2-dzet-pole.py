"""T2, Chapter 10, fig:dzet-pole. The zeta function of Q(sqrt 5) for real s > 1, and the curve 0.4304/(s - 1).

The function is zeta(s) L(s, chi_5), and both factors come from the Hurwitz zeta function by the Euler-Maclaurin formula.
The program checks zeta(2), the closed value 2 pi^4/(75 sqrt 5) at s = 2, and the bounded difference near s = 1.
"""

import math

from mhb.figlib import WIDE, figure


def hurwitz(s, a, n=30):                               # sum over k >= 0 of (k + a)^(-s)
    b = n + a
    return (sum((k + a) ** -s for k in range(n)) + b ** (1 - s) / (s - 1) + b ** -s / 2 + s * b ** (-s - 1) / 12
            - s * (s + 1) * (s + 2) * b ** (-s - 3) / 720)


CHI = (0, 1, -1, -1, 1)


def zeta_k(s):
    return hurwitz(s, 1) * 5 ** -s * sum(CHI[a] * hurwitz(s, a / 5) for a in range(1, 5))


RES = 2 * math.log((1 + math.sqrt(5)) / 2) / math.sqrt(5)
assert abs(hurwitz(2, 1) - math.pi ** 2 / 6) < 1e-9 and abs(RES - 0.4304) < 5e-5
assert abs(zeta_k(2) - 2 * math.pi ** 4 / (75 * math.sqrt(5))) < 1e-9
GAP = [zeta_k(s) - RES / (s - 1) for s in [1.0005 + 0.01 * k for k in range(250)]]
assert 0.5 < min(GAP) and max(GAP) < 1

ALT = ("Two falling curves over the s-axis, for s between 1 and 3.5. Both go up without bound at the vertical dashed line s = 1. The "
       "solid curve comes down to 1, and the dashed curve lies below it and comes down to 0.")

START, TOP = 1.09, 5.4


@figure("t2-dzet-pole", size=(WIDE, 2.6), alt=ALT, aspect="auto")
def plot(c):
    c.axes(0, 3.5, 0, TOP, xlabel="s", ylabel="", xticks=(1, 2, 3), yticks=(1, 2, 3, 4, 5), over=0.12)
    c.segment((1, 0), (1, TOP), color="muted", width=0.5, dash="dashed")
    c.curve([(s, zeta_k(s)) for s in [START + (3.5 - START) * (k / 120) ** 2 for k in range(121)] if zeta_k(s) <= TOP],
            color="accent", width=1.2)
    c.curve([(s, RES / (s - 1)) for s in [1 + RES / TOP + (2.5 - RES / TOP) * (k / 120) ** 2 for k in range(121)]],
            color="ink", width=0.9, dash="dashed")
    c.label((1.45, zeta_k(1.45)), r"\zeta_K(s)", pos="above right", color="accent", size="footnotesize")
    c.label((2.9, 0.62), "0.4304/(s-1)", pos="center", size="footnotesize")
