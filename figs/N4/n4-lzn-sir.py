"""N4, Chapter 9, fig:lzn-sir. The SIR model and its threshold.

S' = -beta S I, I' = beta S I - gamma I, R' = gamma I with beta = 0.3, gamma = 0.1, as fractions of the population.
Left: S, I and R against t on [0, 100] from S = 0.99, I = 0.01. Right: orbits in the plane of S and I from the
points (S0, 1 - S0) of the edge S + I = 1 and from (S0, 0.01), with the threshold S = gamma / beta = 1/3 dashed. Each
orbit rises while S > 1/3, has its top on the dashed line, and ends on the axis I = 0, a line of equilibria. The
program checks that I + S - (gamma / beta) log S is constant along the solutions, that the top of I is at S = 1/3 with
the value 0.3038, and that the final value of S solves s - (1/3) log s = 1 - (1/3) log 0.99.
"""

import math

import numpy as np
from n4kit import draw_orbit, rk4

from mhb.figlib import FULL, figure, style

BETA, GAMMA = 0.3, 0.1
RHO = GAMMA / BETA


def f(t, x):
    s, i, r = x
    return [-BETA * s * i, BETA * s * i - GAMMA * i, GAMMA * i]


def first_integral(s, i):
    return i + s - RHO * math.log(s)


TS, XS = rk4(f, [0.99, 0.01, 0.0], 0.0, 160.0, 16000)
assert max(abs(first_integral(x[0], x[1]) - first_integral(0.99, 0.01)) for x in XS) < 1e-9
K = int(np.argmax(XS[:, 1]))
assert abs(XS[K, 0] - RHO) < 2e-3 and abs(XS[K, 1] - 0.3038) < 1e-4
S_END = float(XS[-1, 0])
assert abs(S_END - RHO * math.log(S_END) - (1 - RHO * math.log(0.99))) < 2e-5  # I(160) is still about 1e-5
assert abs(S_END - 0.0588) < 1e-4
N100 = 10001
SAMPLES = [(float(TS[k]), XS[k]) for k in range(0, N100, 50)]

EDGE = [0.98, 0.85, 0.7, 0.55, 0.4]
LOW = [0.8, 0.6, 0.3]
ORB = [rk4(f, [s, 1 - s, 0.0], 0.0, 120.0, 4800)[1][:, :2] for s in EDGE]
ORB += [rk4(f, [s, 0.01, 0.0], 0.0, 300.0, 6000)[1][:, :2] for s in LOW]
for o in ORB:
    k = int(np.argmax(o[:, 1]))
    assert k == 0 or abs(o[k, 0] - RHO) < 5e-3

ALT = ("Two panels. Left: three curves against time from 0 to 100. S falls from near 1 to about 0.06, I rises to a "
       "peak of about 0.3 near t = 27 and falls back to 0, and R rises from 0 to about 0.94. Right: the triangle "
       "below the line S + I = 1, with curves that start on that line or near the S axis, rise to a top on a dashed "
       "vertical line at S = 1/3 and come down to the S axis further left. A curve that starts left of the dashed "
       "line only falls.")
H_IN = 2.2


@figure("n4-lzn-sir", size=(FULL, H_IN), panels=2, aspect="auto", share=False, alt=ALT)
def sir(a, b):
    a.view(-8, 106, -0.08, 1.08)
    a.axes(0, 100, 0, 1, xlabel="t", ylabel="", xticks=[0, 50, 100], yticks=[0, 0.5, 1], yticklabels=["0", "0.5", "1"])
    for j, name, col in ((0, "S", "series1"), (1, "I", "series3"), (2, "R", "series2")):
        a.path([(t, float(x[j])) for t, x in SAMPLES], color=col, width=style.CURVE)
    a.label((12, 0.93), "S", pos="right", color="series1", size="footnotesize")
    a.label((34, 0.27), "I", pos="right", color="series3", size="footnotesize")
    a.label((60, 0.9), "R", pos="above", color="series2", size="footnotesize")
    a.caption = r"$S$, $I$ and $R$ against $t$"
    box = (0.0, 1.0, 0.0, 1.0)
    b.view(-0.08, 1.08, -0.08, 1.08)
    b.axes(0, 1, 0, 1, xlabel="S", ylabel="I", xticks=[RHO, 1], xticklabels=[r"\gamma/\beta", "1"], yticks=[1],
           yticklabels=["1"], over=0.06)
    b.segment((0, 1), (1, 0), color="muted", width=style.GRID)
    b.segment((RHO, 0), (RHO, 1 - RHO), color="muted", width=style.VECTOR, dash="dashed")
    for o in ORB:
        draw_orbit(b, [(float(p[0]), float(p[1])) for p in o], box, at=0.3, width=style.VECTOR)
    b.caption = r"orbits and the threshold $S = \gamma/\beta$"
