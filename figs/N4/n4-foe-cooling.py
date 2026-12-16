"""N4, Chapter 1, fig:foe-cooling. Newton's law of cooling T' = -k (T - 20) with three starting temperatures.

The solutions are T(t) = 20 + (T0 - 20) e^(-kt) with k = ln(1.4)/5 per minute, the constant of @ex:foe-coffee
(the coffee cools from 90 to 70 degrees in 5 minutes), for T0 = 90, 50 and 5. The program checks with a central
difference that each curve solves the equation, that T(5) = 70 for T0 = 90, and that T reaches 40 at t = 18.62.
"""

import math

from mhb.figlib import WIDE, figure, style

K = math.log(1.4) / 5
A = 20.0
STARTS = (90.0, 50.0, 5.0)


def temp(t0):
    return lambda t: A + (t0 - A) * math.exp(-K * t)


for t0 in STARTS:
    g = temp(t0)
    for t in (1.0, 10.0, 30.0):
        d = 1e-5
        assert abs((g(t + d) - g(t - d)) / (2 * d) + K * (g(t) - A)) < 1e-6
assert abs(temp(90)(5) - 70) < 1e-12
T40 = math.log(3.5) / K
assert abs(T40 - 18.62) < 0.005

ALT = ("Three curves of temperature against time over one hour. One starts at 90 degrees and falls, one starts "
       "at 50 and falls, one starts at 5 and rises. All three approach the dashed line of the room temperature, "
       "20 degrees. A point marks the time 18.6 minutes, when the hottest curve passes 40 degrees.")
H_IN = 2.1


@figure("n4-foe-cooling", size=(WIDE, H_IN), aspect="auto", alt=ALT)
def cooling(c):
    c.view(-4, 68, -8, 100)
    c.axes(0, 60, 0, 92, xlabel="t", ylabel="T", xticks=[10, 20, 30, 40, 50, 60], yticks=[20, 40, 60, 80])
    c.segment((0, A), (60, A), color="muted", width=style.CTRL, dash="dashed")
    for t0 in STARTS:
        c.function(temp(t0), 0, 60, n=200, color="accent" if t0 == 90 else "ink",
                   width=style.CURVE if t0 == 90 else style.VECTOR)
    c.point((T40, 40), color="accent")
    c.label((T40, 40), r"(18.6, 40)", pos="above right", color="accent", size="footnotesize")
