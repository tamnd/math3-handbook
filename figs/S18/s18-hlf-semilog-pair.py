"""S18, Chapter 10, fig:hlf-semilog-pair (05-hlf-semi-log.md).

(a) The points (t, 50 * 1.5^t), t = 0..8, on ordinary axes. (b) The points (t, log10 Q) on the line
y = log 50 + t log 1.5.
"""
import math

from mhb.figlib import FULL, figure

Q = lambda t: 50 * 1.5 ** t
PTS = [(t, Q(t)) for t in range(9)]
LOG = [(t, math.log10(v)) for t, v in PTS]
M, C = math.log10(1.5), math.log10(50)
assert all(abs(y - (C + M * t)) < 1e-12 for t, y in LOG)
assert round(C, 3) == 1.699 and round(M, 3) == 0.176


@figure("s18-hlf-semilog-pair", size=(FULL, 2.0), panels=2, share=False, aspect="auto", alt="Left: nine points from 50 at t = 0 to about 1281 at t = 8, on a rising curve. Right: the same points with the height log Q, from 1.70 to 3.11, all on a straight line.")
def fig(a, b):
    a.axes(0, 8.6, 0, 1350, xlabel="t", ylabel="Q", xticks=[2, 4, 6, 8], yticks=[400, 800, 1200])
    a.function(Q, 0, 8, color="light")
    a.points(PTS, color="series1", r=1.4)
    a.caption = r"$Q$ against $t$"
    b.axes(0, 8.6, 0, 3.4, xlabel="t", ylabel=r"\log Q", xticks=[2, 4, 6, 8], yticks=[1, 2, 3])
    b.function(lambda t: C + M * t, 0, 8.4, color="series1")
    b.points(LOG, color="series1", r=1.4)
    b.label((5, C + M * 5), r"y = 1.699 + 0.176\,t", pos="below right", size="footnotesize", color="series1")
    b.caption = r"$\log Q$ against $t$"
