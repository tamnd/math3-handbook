"""N9, Chapter 1, fig:pcl-characteristics. The two families of characteristics of u_tt = u_xx (c = 1).

The solid lines are x - t = k and the dashed lines x + t = k for multiples k of 1/2, clipped to |x| <= 2, 0 <= t <= 2.
The program checks that the end points of each segment lie on its line and in the window, and that a sample
F(x + t) + G(x - t) solves the equation by differences.
"""

import math

from mhb.figlib import WIDE, figure

XM, TM = 2.0, 2.0


def clip(k, s):
    """The segment of the line x + s t = k in the window."""
    ts = [t for t in (0.0, TM) if abs(k - s * t) <= XM + 1e-12]
    for x in (-XM, XM):
        t = s * (k - x)
        if -1e-12 <= t <= TM + 1e-12:
            ts.append(t)
    return (k - s * min(ts), min(ts)), (k - s * max(ts), max(ts))


LINES = [(s, s * i / 2) for s in (1, -1) for i in range(-3, 8)]
SEGMENTS = [(s, clip(k, s)) for s, k in LINES]
for (s, k), (_, ends) in zip(LINES, SEGMENTS):
    for x, t in ends:
        assert abs(x + s * t - k) < 1e-12 and abs(x) <= XM + 1e-12 and 0 <= t <= TM


def u(x, t):
    return math.exp(-(x + t) ** 2) + math.sin(x - t)


h = 1e-4
utt = (u(0.3, 0.5 + h) - 2 * u(0.3, 0.5) + u(0.3, 0.5 - h)) / h ** 2
uxx = (u(0.3 + h, 0.5) - 2 * u(0.3, 0.5) + u(0.3 - h, 0.5)) / h ** 2
assert abs(utt - uxx) < 1e-5

ALT = ("The upper half of the plane with the x-axis and the t-axis. Solid lines rise to the right at 45 degrees, dashed "
       "lines rise to the left at 45 degrees, and together they form a net of squares.")


@figure("n9-pcl-characteristics", size=(WIDE * 0.85, 1.95), aspect="equal", alt=ALT)
def net(c):
    c.view(-2.2, 3.6, -0.35, 2.5)
    for s, (p, q) in SEGMENTS:
        if s == 1:
            c.segment(p, q, color="series2", dash="dashed", width=0.8)
        else:
            c.segment(p, q, color="series1", width=0.8)
    c.path([(-2.1, 0), (2.4, 0)], color="ink", width=0.5, arrow="->")
    c.path([(0, 0), (0, 2.3)], color="ink", width=0.5, arrow="->")
    c.label((2.4, 0), "x", pos="right", gap=2)
    c.label((0, 2.3), "t", pos="right", gap=3)
    c.segment((2.35, 1.6), (2.65, 1.6), color="series1", width=0.8)
    c.label((2.65, 1.6), r"x - t", pos="right", size="footnotesize", gap=3)
    c.segment((2.35, 1.1), (2.65, 1.1), color="series2", dash="dashed", width=0.8)
    c.label((2.65, 1.1), r"x + t", pos="right", size="footnotesize", gap=3)
