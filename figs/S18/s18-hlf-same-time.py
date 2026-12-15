"""S18, Chapter 10, fig:hlf-same-time (01-hlf-doubling-time.md).

Q(t) = 3 * 1.5^t on [0, 6.3]. From t0 = 0.5, the times t0 + kT (k = 0..3) with T = log 2 / log 1.5, the dots on the
curve and their heights, each twice the one before. Braces under the axis mark the equal gaps T.
"""
import math

from mhb.figlib import FULL, figure

Q = lambda t: 3 * 1.5 ** t
T = math.log(2) / math.log(1.5)
T0 = 0.5
PTS = [(T0 + k * T, Q(T0 + k * T)) for k in range(4)]
assert all(abs(PTS[k + 1][1] - 2 * PTS[k][1]) < 1e-9 for k in range(3))
assert round(T, 2) == 1.71 and [round(v, 2) for _, v in PTS] == [3.67, 7.35, 14.7, 29.39]


@figure("s18-hlf-same-time", size=(FULL * 0.85, 2.5), aspect="auto", alt="The curve Q = 3 times 1.5 to the t rises from 3 to about 38. Four dots on it at equally spaced times 0.5, 2.21, 3.92 and 5.63 have the heights 3.67, 7.35, 14.7 and 29.4. Braces under the time axis mark three equal gaps of length T = 1.71.")
def fig(c):
    c.axes(0, 6.4, 0, 40, xlabel="t", ylabel="Q", xticks=[1, 2, 3, 4, 5, 6], yticks=[10, 20, 30, 40])
    c.function(Q, 0, 6.3, color="series1")
    for t, v in PTS:
        c.segment((t, 0), (t, v), color="muted", dash="dashed")
        c.segment((0, v), (t, v), color="light", dash="dashed")
        c.point((t, v), color="series1")
    for (t, v), s in zip(PTS, ["3.67", "7.35", "14.7", "29.4"]):
        c.label((t, v), s, pos="below right", size="footnotesize", math=False)
    for k in range(3):
        a, b = PTS[k][0], PTS[k + 1][0]
        c.brace((b, -3.2), (a, -3.2), label="T", size="footnotesize")
