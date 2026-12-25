"""N12, Chapter 3, fig:spbd-opening. The values of 2 - 2 cos(theta) follow the arcsine law.

(a) The symbol g(theta) = 2 - 2 cos(theta) of -Delta on l^2(Z), for theta in [-pi, pi]. (b) The histogram, in 40
bins of width 0.1, of g at 20000 equally spaced points of [-pi, pi), against the arcsine density
1/(pi sqrt(lambda (4 - lambda))) of the spectral measure of delta_0. The program checks that the histogram has mass 1
and that each bin is within 2e-3 of the exact bin mass (2/pi)(arcsin sqrt(b/4) - arcsin sqrt(a/4)), and it checks the
first moments 2 and 6 of the sample.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure

M = 20000
TH = -math.pi + 2 * math.pi * np.arange(M) / M
G = 2 - 2 * np.cos(TH)
NB = 40
EDGES = np.linspace(0, 4, NB + 1)
COUNTS, _ = np.histogram(G, bins=EDGES)
HEIGHT = COUNTS / M / 0.1
assert COUNTS.sum() == M


def bin_mass(a, b):
    return 2 / math.pi * (math.asin(math.sqrt(b / 4)) - math.asin(math.sqrt(a / 4)))


for i in range(NB):
    assert abs(COUNTS[i] / M - bin_mass(EDGES[i], EDGES[i + 1])) < 2e-3, i
assert abs(G.mean() - 2) < 1e-12 and abs((G ** 2).mean() - 6) < 1e-9
YMAX = 1.2
assert HEIGHT.max() < YMAX


def arcsine(x):
    return 1 / (math.pi * math.sqrt(x * (4 - x)))


ALT = ("Two panels. Left: the curve 2 - 2 cos theta for theta from -pi to pi, a valley that is 0 at theta = 0 and 4 "
       "at the two ends. Right: a histogram of its values on [0, 4] in 40 bars, tall at both ends and low in the "
       "middle, with the arcsine density drawn over it as a U-shaped curve that follows the bars.")


@figure("n12-spbd-opening", size=(FULL, 2.0), panels=2, share=False, aspect="auto", alt=ALT)
def opening(a, b):
    a.axes(-math.pi, math.pi, 0, 4.2, xlabel=r"\theta", ylabel="g", xticks=[-math.pi, math.pi],
           xticklabels=[r"-\pi", r"\pi"], yticks=[2, 4], origin=(0, 0))
    a.function(lambda t: 2 - 2 * math.cos(t), -math.pi, math.pi, n=200, color="accent")
    b.axes(0, 4, 0, YMAX, xlabel=r"\lambda", ylabel="", xticks=[1, 2, 3, 4], yticks=[0.5, 1])
    for i in range(NB):
        x0, x1, h = EDGES[i], EDGES[i + 1], HEIGHT[i]
        b.region([(x0, 0), (x1, 0), (x1, h), (x0, h)], color="accent", k=0.75, edge="accent", width=0.3)
    b.function(arcsine, 0.07, 3.93, n=300, color="ink", width=0.9)
    a.caption = r"$g(\theta) = 2 - 2\cos\theta$"
    b.caption = "histogram of the values, and the arcsine density"
