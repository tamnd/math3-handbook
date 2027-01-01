"""C23, Chapter 4, fig:sirm-town. The invented town of sec:sirm-opening: the SIR model eq:sirm-sir with
beta = 2/7, gamma = 1/7 per day, s(0) = 0.9999 and i(0) = 0.0001, solved by the classical Runge-Kutta method.

The program checks the values of the table of sec:sirm-opening, the peak 0.15348 near day 63.5 and the limit
s_inf = 0.20315 of thm:sirm-final-size.
"""

import math

from mhb.figlib import figure

BETA, GAMMA = 2 / 7, 1 / 7
H, TMAX = 0.05, 160.0
N = int(round(TMAX / H))


def field(s, i):
    return -BETA * s * i, BETA * s * i - GAMMA * i


S, I = [0.9999], [0.0001]
for _ in range(N):
    s, i = S[-1], I[-1]
    a1, b1 = field(s, i)
    a2, b2 = field(s + H / 2 * a1, i + H / 2 * b1)
    a3, b3 = field(s + H / 2 * a2, i + H / 2 * b2)
    a4, b4 = field(s + H * a3, i + H * b3)
    S.append(s + H / 6 * (a1 + 2 * a2 + 2 * a3 + a4))
    I.append(i + H / 6 * (b1 + 2 * b2 + 2 * b3 + b4))
R = [1 - s - i for s, i in zip(S, I)]

TABLE = ((20, 0.9966, 0.0017), (40, 0.9444, 0.0270), (60, 0.5818, 0.1474), (80, 0.2781, 0.0820),
         (100, 0.2165, 0.0184), (120, 0.2056, 0.0035), (150, 0.2033, 0.0003))
for t, sv, iv in TABLE:
    k = int(round(t / H))
    assert abs(S[k] - sv) < 5e-5 and abs(I[k] - iv) < 5e-5, (t, S[k], I[k])
KMAX = max(range(N + 1), key=lambda k: I[k])
assert abs(KMAX * H - 63.5) < 0.3 and abs(I[KMAX] - 0.15348) < 1e-5, (KMAX * H, I[KMAX])
assert abs(1 - (1 + math.log(1.9998)) / 2 - 0.15348) < 5e-6
assert abs(S[KMAX] - 0.5) < 2e-3
X = 0.0
for _ in range(10000):
    X = 0.9999 * math.exp(-2 * (1 - X))
assert abs(X - 0.20315) < 5e-6 and 0 < S[-1] - X < 1e-4

ALT = ("Time in days from 0 to 160 across, fractions from 0 to 1 up. The susceptible fraction s stays near 1 until "
       "day 40, falls steeply through the dashed line s = 1/2 near day 63 and levels off at 0.20. The ill fraction i "
       "is near 0 until day 40, has a peak of 0.15 near day 63 and falls back to 0 by day 140. The recovered "
       "fraction r rises from 0 to 0.80.")


@figure("c23-sirm-town", size=(0.7 * 5.3, 2.2), aspect="auto", alt=ALT)
def town(c):
    c.axes(0, 165, 0, 1.1, xlabel="t", ylabel="", xticks=[40, 80, 120, 160], yticks=[0.5, 1], over=0.08)
    c.segment((0, 0.5), (160, 0.5), color="muted", dash="dashed")
    c.curve([(k * H, S[k]) for k in range(0, N + 1, 10)], color="series1")
    c.curve([(k * H, I[k]) for k in range(0, N + 1, 10)], color="series2")
    c.curve([(k * H, R[k]) for k in range(0, N + 1, 10)], color="series3")
    c.label((150, S[int(150 / H)]), "s", pos="above", size="footnotesize", color="series1")
    c.label((KMAX * H, I[KMAX]), "i", pos="above right", size="footnotesize", color="series2")
    c.label((150, R[int(150 / H)]), "r", pos="above", size="footnotesize", color="series3")
