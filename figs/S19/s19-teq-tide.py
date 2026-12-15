"""S19, Chapter 12, fig:teq-tide (index.md).

The tide model d(t) = 2.7 + 1.9 cos(2 pi (t - 3) / 12.4) of Chapter 7 on [0, 24] and the line d = 2.
The equation d(t) = 2 has four solutions in [0, 24]: about 6.84, 11.56, 19.24 and 23.96.
"""
import math

from mhb.figlib import FULL, figure

T = 12.4


def d(t):
    return 2.7 + 1.9 * math.cos(2 * math.pi * (t - 3) / T)


B = math.acos(-0.7 / 1.9)
SOLS = [3 + T * B / (2 * math.pi), 3 + T - T * B / (2 * math.pi), 3 + T + T * B / (2 * math.pi), 3 + 2 * T - T * B / (2 * math.pi)]
assert all(0 <= t <= 24 and abs(d(t) - 2) < 1e-12 for t in SOLS)
assert [round(t, 2) for t in SOLS] == [6.84, 11.56, 19.24, 23.96]
assert d(9.2) < 2 and d(15) > 2 and d(21.6) < 2


@figure("s19-teq-tide", size=(FULL, 2.2), aspect="auto", alt="The graph of the depth of the water in a harbour from midnight to midnight, a wave between 0.8 m and 4.6 m. A dashed horizontal line at the depth 2 m meets the wave at four marked times, about 6.8, 11.6, 19.2 and 24.0 hours. Between the first two and between the last two the wave lies below the line.")
def tide(a):
    a.axes(-0.5, 25.5, -0.4, 5.3, xlabel="t", ylabel="d", xticks=[6, 12, 18, 24], yticks=[2, 4])
    a.function(d, 0, 24, n=400, color="muted")
    a.segment((0, 2), (24, 2), dash="dashed", color="muted")
    a.label((0, 2), "d = 2", pos="above right", size="footnotesize")
    for t in SOLS:
        a.point((t, 2), color="accent")
    a.label((SOLS[0], 2), "6.84", pos="above right", color="accent", size="footnotesize")
    a.label((SOLS[1], 2), "11.56", pos="above left", color="accent", size="footnotesize")
