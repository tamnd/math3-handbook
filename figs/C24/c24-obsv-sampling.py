"""C24, Chapter 3, fig:obsv-sampling. Two outputs of the oscillator x1' = x2, x2' = -x1, y = x1 through the same samples.

The starts (1, 0) and (1, 0.8) give y = cos t and y = cos t + 0.8 sin t. With the step h = pi the samples are
y(k pi) = (-1)^k for both, k = 0, ..., 4. The program checks this, and it checks that the difference 0.8 sin t is not 0
between the samples.
"""

import math

import numpy as np

from mhb.figlib import figure

H = math.pi
TS = np.linspace(0, 4 * math.pi, 400)
Y1 = np.cos(TS)
Y2 = np.cos(TS) + 0.8 * np.sin(TS)
SAMPLES = [(k * H, (-1) ** k) for k in range(5)]
for t, v in SAMPLES:
    assert abs(math.cos(t) - v) < 1e-12 and abs(math.cos(t) + 0.8 * math.sin(t) - v) < 1e-12
assert abs(0.8 * math.sin(H / 2)) > 0.79
assert 1.27 < Y2.max() < 1.29

ALT = ("A graph with the time t from 0 to 4 pi on the horizontal axis. A thin curve y = cos t and a thicker curve "
       "y = cos t + 0.8 sin t oscillate between about -1.3 and 1.3. Five dots at t = 0, pi, 2 pi, 3 pi and 4 pi, at "
       "the heights 1, -1, 1, -1 and 1, lie on both curves.")


@figure("c24-obsv-sampling", size=(3.6, 1.9), aspect="auto", alt=ALT)
def sampling(a):
    a.view(-0.6, 14.2, -1.75, 1.85)
    a.axes(0, 13.2, -1.5, 1.5, xlabel="t", ylabel="y", xticks=[math.pi * k for k in range(1, 5)],
           xticklabels=[r"\pi", r"2\pi", r"3\pi", r"4\pi"], yticks=[-1, 1], over=0.35)
    a.curve(np.column_stack([TS, Y1]), color="series1", width=0.9)
    a.curve(np.column_stack([TS, Y2]), color="series2")
    for p in SAMPLES:
        a.point(p, color="ink", r=2.2)
