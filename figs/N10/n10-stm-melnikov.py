"""N10, Chapter 3, fig:stm-melnikov. The Melnikov function of the forced Duffing equation, omega = 1, delta = 0.25.

M(t0) = -(4/3) delta + sqrt(2) pi gamma omega sech(pi omega / 2) sin(omega t0) (eq:stm-duffing-melnikov). The
program evaluates the integral eq:stm-melnikov along q0(t) = (sqrt2 sech t, -sqrt2 sech t tanh t) by Simpson's rule
with T_c = 40 and n = 4000 (alg:stm-melnikov) at 13 phases, checks it against the formula to 1e-10, checks the
threshold gamma = 0.7530 delta = 0.1883, and the zeros arcsin s and pi - arcsin s with s = 0.6275 for gamma = 0.3.
"""

import math

import numpy as np

from mhb.figlib import figure, style

OM, DE = 1.0, 0.25


def closed(t0, ga):
    return -4 / 3 * DE + math.sqrt(2) * math.pi * ga * OM / math.cosh(math.pi * OM / 2) * math.sin(OM * t0)


def simpson(t0, ga, T=40.0, n=4000):
    t = np.linspace(-T, T, 2 * n + 1)
    y = -math.sqrt(2) / np.cosh(t) * np.tanh(t)
    w = y * (ga * np.cos(OM * (t + t0)) - DE * y)
    c = np.full(2 * n + 1, 2.0)
    c[1::2] = 4.0
    c[0] = c[-1] = 1.0
    return float(np.dot(c, w)) * (T / n) / 3


PH = [2 * math.pi * k / 12 for k in range(13)]
PTS = {ga: [(t, simpson(t, ga)) for t in PH] for ga in (0.3, 0.15)}
for ga, pts in PTS.items():
    assert all(abs(m - closed(t, ga)) < 1e-10 for t, m in pts)
THR = 4 * math.cosh(math.pi / 2) / (3 * math.sqrt(2) * math.pi)
assert round(THR, 4) == 0.7530 and round(THR * DE, 3) == 0.188
S = (4 / 3 * DE) / (math.sqrt(2) * math.pi * 0.3 / math.cosh(math.pi / 2))
assert round(S, 4) == 0.6275
Z = [math.asin(S), math.pi - math.asin(S)]
assert all(abs(closed(z, 0.3)) < 1e-12 for z in Z)
assert max(closed(t / 100, 0.15) for t in range(629)) < 0

ALT = ("A horizontal axis for the phase t0 from 0 to 2 pi, and two sine-shaped curves pushed down by a constant. "
       "The accent curve rises above the axis between two dots, its zeros; the black curve stays below the axis. "
       "Small open circles on both curves mark values computed by numerical integration.")


@figure("n10-stm-melnikov", size=(3.9, 2.2), aspect="auto", alt=ALT)
def melnikov(c):
    c.axes(0, 2 * math.pi, -0.9, 0.3, xticks=[math.pi, 3 * math.pi / 2, 2 * math.pi],
           xticklabels=[r"\pi", r"3\pi/2", r"2\pi"], yticks=[-0.5], xlabel="t_0", ylabel="M", over=0.6)
    for ga, col in ((0.3, "accent"), (0.15, "ink")):
        c.function(lambda t, g=ga: closed(t, g), 0, 2 * math.pi, n=200, color=col,
                   width=style.CURVE if col == "accent" else style.VECTOR)
        for p in PTS[ga]:
            c.point(p, r=1.3, color=col, hollow=True)
    for z in Z:
        c.point((z, 0), r=1.7, color="accent")
    c.label((3 * math.pi / 2, closed(3 * math.pi / 2, 0.3)), r"\gamma = 0.3", pos="below")
    c.label((3 * math.pi / 2, closed(3 * math.pi / 2, 0.15)), r"\gamma = 0.15", pos="above")
