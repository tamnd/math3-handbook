"""S24, Chapter 9, fig:sec-sin-slopes (04-sec-exp-sin.md).

The graph of y = sin x on [0, 2 pi] with short tangents at 0, pi/2, pi, 3 pi/2 and 2 pi, of slopes cos x = 1, 0, -1,
0 and 1.
"""
import math

from mhb.figlib import FULL, figure

PTS = [k * math.pi / 2 for k in range(5)]
SL = [math.cos(a) for a in PTS]
assert [round(s) for s in SL] == [1, 0, -1, 0, 1]
for a, s in zip(PTS, SL):
    assert abs((math.sin(a + 1e-7) - math.sin(a)) / 1e-7 - s) < 1e-6

ALT = ("The sine wave for x from 0 to 2 pi, rising from 0 to 1 at pi/2, falling to -1 at 3 pi/2 and back to 0. "
       "Short dashed tangent lines at x = 0, pi/2, pi, 3 pi/2 and 2 pi: rising at slope 1, level, falling at slope "
       "-1, level, and rising at slope 1.")


@figure("s24-sec-sin-slopes", size=(FULL * 0.9, 1.7), aspect="equal", alt=ALT)
def sin_slopes(c):
    c.axes(-0.2, 6.6, -1.4, 1.4, xticks=PTS[1:], yticks=[-1, 1],
           xticklabels=["\\frac{\\pi}{2}", "\\pi", "\\frac{3\\pi}{2}", ""], zero=False)
    c.label((2 * math.pi, 0), "2\\pi", pos="below right", size="footnotesize")   # off the tangent
    c.function(math.sin, 0, 2 * math.pi)
    for a, s in zip(PTS, SL):
        d = 0.55 / math.hypot(1, s)
        c.segment((a - d, math.sin(a) - s * d), (a + d, math.sin(a) + s * d), color="ink", dash="dashed", width=0.9)
        c.point((a, math.sin(a)), color="ink", r=1.5)
    for a, s, pos in zip(PTS, ("1", "0", "-1", "0", "1"), ("above left", "above", "above right", "below", "above left")):
        c.label((a, math.sin(a)), s, pos=pos, size="footnotesize", gap=6)
