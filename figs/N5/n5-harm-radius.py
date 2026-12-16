"""N5, Chapter 8, fig:harm-radius.

The Poisson integral u(re^{i theta}) = 1/2 + (1/pi) arctan(2r sin theta/(1 - r^2)) of the boundary values 1 on the
upper half and 0 on the lower half of the circle, for theta in [-pi, pi] and r = 0.5, 0.9, 0.99, and the step.

The method: the program compares the formula with the Poisson integral, computed with 20000 midpoints, at three
points, and checks the value 1/2 at theta = 0 and theta = pi.
"""

import math

from mhb.figlib import HALF, figure

RS = [0.5, 0.9, 0.99]


def u(r, th):
    return 0.5 + math.atan(2 * r * math.sin(th) / (1 - r * r)) / math.pi


def poisson(r, th, n=20000):
    s = 0.0
    for k in range(n // 2):
        t = math.pi * (k + 0.5) / (n // 2)
        s += (1 - r * r) / (1 - 2 * r * math.cos(th - t) + r * r)
    return s / n


for r, th in [(0.5, 1.0), (0.9, -2.0), (0.5, 2.8)]:
    assert abs(poisson(r, th) - u(r, th)) < 1e-6
assert all(abs(u(r, 0) - 0.5) < 1e-15 and abs(u(r, math.pi) - 0.5) < 1e-12 for r in RS)
ALT = ("A graph over theta from -pi to pi. A step function is 0 for negative theta and 1 for positive theta. Three "
       "smooth curves pass through one half at theta = 0 and at the two ends; the curve for r = 0.5 is a gentle "
       "wave, and the curves for r = 0.9 and 0.99 come close to the step.")
STYLE = [("series1", "solid"), ("series2", "dashed"), ("series3", "dotted")]


@figure("n5-harm-radius", size=(HALF, 2.0), aspect="auto", alt=ALT)
def radius(a):
    a.view(-4.0, 4.1, -0.2, 1.25)
    a.axes(-3.4, 3.4, 0, 1.15, xlabel=r"\theta", ylabel="", xticks=[-math.pi, 0, math.pi],
           xticklabels=[r"-\pi", "0", r"\pi"], yticks=[0.5, 1], origin=(-3.4, 0), zero="", over=0.15)
    a.segment((-math.pi, 0), (0, 0), color="muted", width=1.4)
    a.segment((0, 1), (math.pi, 1), color="muted", width=1.4)
    for r, (c, d) in zip(RS, STYLE):
        a.function(lambda t, r=r: u(r, t), -math.pi, math.pi, n=800, color=c, width=0.9, dash=d)
    a.label((1.5, u(0.5, 1.5)), "r = 0.5", pos="below", size="scriptsize", color="series1")
    a.label((-1.5, u(0.9, -1.5)), "r = 0.9", pos="above", size="scriptsize", color="series2")
