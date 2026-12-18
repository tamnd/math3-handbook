"""N6, Chapter 4, fig:mfn-image. The square map carries Lebesgue measure on [0, 1] to a measure with a density.

T(x) = x^2 on [0, 1]. The quarters [0, 1/4], [1/4, 1/2], [1/2, 3/4] and [3/4, 1] of the x-axis go to the intervals
[0, 1/16], [1/16, 1/4], [1/4, 9/16] and [9/16, 1] of the y-axis, each of measure 1/4 for nu = T_* m. Left: the graph,
with each quarter and its image in one series colour. Right: the density 1/(2 sqrt y) of nu with the four strips
under it, in the same colours; the curve is cut at height 3, since the density is unbounded near 0.

The program checks that each strip has area 1/4 by a midpoint sum, and that the four images are the preimages
under T of the quarters' images, so that nu([a, b]) = sqrt(b) - sqrt(a).
"""

import math

from mhb.figlib import FULL, figure

QX = [0, 0.25, 0.5, 0.75, 1]
QY = [x * x for x in QX]
assert QY == [0, 0.0625, 0.25, 0.5625, 1]
COLOURS = ["series1", "series2", "series3", "series4"]
CAP = 3.0


def density(y):
    return 1 / (2 * math.sqrt(y))


for a, b in zip(QY, QY[1:]):
    k = 20000
    area = sum(density(a + (b - a) * (i + 0.5) / k) for i in range(k)) * (b - a) / k
    assert abs(area - 0.25) < 2e-3, (a, b, area)
    assert abs(math.sqrt(b) - math.sqrt(a) - 0.25) < 1e-12


def strip(a, b, n=60):
    lo = max(a, 1 / (4 * CAP * CAP))
    pts = [(a, 0), (a, CAP)] if lo > a else [(a, 0)]
    pts += [(lo + (b - lo) * i / n, density(lo + (b - lo) * i / n)) for i in range(n + 1)]
    return pts + [(b, 0)]


ALT = ("Two panels. Left: the parabola y = x squared over the unit square. The four quarters of the x-axis are drawn "
       "in four colours, and dashed lines carry them up to the curve and across to the y-axis, where they become "
       "four intervals of very different lengths: the first is short, the last is long. Right: the curve 1 over 2 "
       "root y on the unit interval, very tall near 0 and cut at height 3, with four shaded strips under it in the "
       "same colours; all four strips have the same area.")


@figure("n6-mfn-image", size=(FULL * 0.95, 2.1), panels=2, share=False, aspect="auto", alt=ALT)
def image(a, b):
    a.axes(0, 1.05, 0, 1.05, xlabel="x", ylabel="y", xticks=[0.5, 1], yticks=[0.25, 1], over=0.1)
    a.function(lambda x: x * x, 0, 1, n=120, color="ink", width=1.2)
    for i in range(4):
        a.segment((QX[i], 0), (QX[i + 1], 0), color=COLOURS[i], width=2.4)
        a.segment((-0.0, QY[i]), (0, QY[i + 1]), color=COLOURS[i], width=2.4)
        x = QX[i + 1]
        a.path([(x, 0), (x, x * x), (0, x * x)], color="muted", width=0.4, dash="dashed")
    a.caption = r"$y = x^2$"
    b.axes(0, 1.05, 0, CAP, xlabel="y", ylabel="", xticks=[0.25, 1], yticks=[1, 2, 3], over=0.4)
    for i in range(4):
        b.region(strip(QY[i], QY[i + 1]), color=COLOURS[i], k=0.65, edge=COLOURS[i], width=0.4)
    b.function(density, 1 / (4 * CAP * CAP), 1, n=200, color="ink", width=1.2)
    b.caption = r"the density $\frac{1}{2\sqrt{y}}$ of $\nu$"
