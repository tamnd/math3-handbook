"""C23, Chapter 3, fig:popm-births. The births of ex:popm-gamma-births: k(a) = 2.25 a e^-a, r = 0.5, and the
start e^-rb l(b) on the ages b < 1. The curve e^-rt B(t) solves the renewal equation by the trapezoid rule, as
renewal.go does; e^-rt G(t) = K(t) - K(t + 1) with K(t) = (1 + 1.5 t) e^-1.5t.

The program checks the values 0.4422 at t = 0, 0.6012 at t = 1 and 0.6091 at t = 2 of the table of the text, and
the limit c* = 1 - e^-1.5 (1.75) = 0.60952.
"""

import math

from mhb.figlib import figure

BETA = 1.5
H, TMAX = 0.005, 6.0
N = int(round(TMAX / H))
CSTAR = 1 - math.exp(-BETA) * (1 + BETA / 2)
assert abs(CSTAR - 0.60952) < 5e-6


def kbig(t):
    return (1 + BETA * t) * math.exp(-BETA * t)


Z = [kbig(i * H) - kbig(i * H + 1) for i in range(N + 1)]
KT = [BETA ** 2 * i * H * math.exp(-BETA * i * H) for i in range(N + 1)]
B = [0.0] * (N + 1)
for i in range(N + 1):
    s = Z[i] + sum(H * KT[j] * B[i - j] for j in range(1, i))
    if i > 0:
        s += H / 2 * KT[i] * B[0]
    B[i] = s / (1 - H / 2 * KT[0])
for t, v in ((0, 0.4422), (1, 0.6012), (2, 0.6091)):
    assert abs(B[int(round(t / H))] - v) < 5e-5, (t, B[int(round(t / H))])
assert abs(B[-1] - CSTAR) < 5e-5

ALT = ("Time t from 0 to 6 across. A dashed horizontal line at 0.61 marks the limit c*. The curve of the births, "
       "divided by e to the rt, starts at 0.44 and rises to the dashed line by t = 2. The curve of the births to the "
       "first females starts at 0.44, rises a little to 0.50 near t = 0.3, and then falls to 0.")


@figure("c23-popm-births", size=(0.7 * 5.3, 2.2), aspect="auto", alt=ALT)
def births(c):
    c.axes(0, 6.3, 0, 0.75, xlabel="t", ylabel="", xticks=[1, 2, 3, 4, 5, 6], yticks=[0.2, 0.4, 0.6], over=0.08)
    c.segment((0, CSTAR), (6.2, CSTAR), color="muted", dash="dashed")
    c.label((6.2, CSTAR), "c^*", pos="above left", size="footnotesize", color="muted")
    c.curve([(i * H, B[i]) for i in range(0, N + 1, 4)], color="series1")
    c.curve([(i * H, Z[i]) for i in range(0, N + 1, 4)], color="series2")
    c.label((3, B[int(3 / H)] - 0.02), "e^{-rt} B(t)", pos="below", size="footnotesize", color="series1")
    c.label((1.6, Z[int(1.6 / H)]), "e^{-rt} G(t)", pos="above right", size="footnotesize", color="series2")
