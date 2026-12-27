"""N23, Chapter 10, fig:lopc-gibbs. The cut-off inversion integral of 1/(1 + s) on the imaginary axis for T = 10, 20, 80.

The program computes the integral (1/pi) int_0^T (cos yt + y sin yt)/(1 + y^2) dy by Simpson's rule.
"""

import math

from mhb.figlib import FULL, figure

A, B = -0.6, 1.6


def integral(cut, t):
    n = 2 * int(20 + cut * (3 + 4 * abs(t)))
    h = cut / n
    s = 0.0
    for j in range(n + 1):
        y = j * h
        w = 1 if j in (0, n) else 4 if j % 2 else 2
        s += w * (math.cos(y * t) + y * math.sin(y * t)) / (1 + y * y)
    return s * h / 3 / math.pi


GRAPHS = {}
for _cut, _n in ((10, 210), (20, 300), (80, 900)):
    GRAPHS[_cut] = [(A + (B - A) * j / _n, integral(_cut, A + (B - A) * j / _n)) for j in range(_n + 1)]
TOP = {cut: max(p[1] for p in g) for cut, g in GRAPHS.items()}
assert abs(integral(80, 0) - math.atan(80) / math.pi) < 1e-6
assert TOP[10] < TOP[20] < 1 < TOP[80] < 1.0895 and TOP[80] > 1.04

ALT = ("Three waves that swing around 0 for t < 0, rise through about one half at t = 0, go above a falling grey curve "
       "and then follow it. The wave for the "
       "largest T has the shortest wavelength and the steepest rise. Its first top is the highest and lies closest to the "
       "jump, a little below a dashed line above the height 1. The tops of the other two are lower than 1.")


@figure("n23-lopc-gibbs", size=(FULL * 0.95, 2.9), aspect="auto", alt=ALT)
def gibbs(c):
    c.axes(A, B, -0.15, 1.2, xlabel="t", ylabel="", xticks=[0.5, 1, 1.5], yticks=[0.5, 1], over=0.05, zero="",
           origin=(0, 0))
    c.tick((-0.5, 0), (0, 1))
    c.label((-0.5, 0), "-0.5", pos="above", size="footnotesize", gap=8)
    c.path([(A, 0), (0, 0)], color="muted", width=2.4)
    c.path([(0, 0), (0, 1)], color="muted", width=0.8, dash="dotted")
    c.path([(B * j / 100, math.exp(-B * j / 100)) for j in range(101)], color="muted", width=2.4)
    c.segment((A, 1.0895), (B, 1.0895), color="ink", width=0.6, dash="dashed")
    for cut, col, w in ((10, "series3", 1.1), (20, "series2", 1.1), (80, "series1", 0.9)):
        c.path(GRAPHS[cut], color=col, width=w)
    for k, (cut, col) in enumerate(((10, "series3"), (20, "series2"), (80, "series1"))):
        y = 0.92 - 0.14 * k
        c.segment((1.15, y), (1.25, y), color=col, width=1.3)
        c.label((1.25, y), f"T = {cut}", pos="right", size="footnotesize", color=col, gap=4)
