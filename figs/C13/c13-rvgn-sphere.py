"""C13, Chapter 2, fig:rvgn-sphere. Histograms of the height Theta_3 of 10^5 points on S^2, each from SplitMix64 with
the seed 81 and the uniform double of Definition def:rvgn-float-uniform; 40 bins of width 0.05 on [-1, 1].
(a) Normalised normal vectors Z/|Z|, with the normal values from the method of Box and Muller (both values of each
pair, three per point), against the flat density 1/2 of Proposition prop:rvgn-sphere. (b) A uniform polar angle
theta = pi U and a uniform longitude 2 pi U', so Theta_3 = cos theta, against the density 1/(pi sqrt(1 - t^2)),
cut at the height 2.2. Checked: in (a) the chi-squared statistic against the flat law is below 90 for 39 degrees of
freedom, and the share of |Theta_3| > 0.9 is within 4.5 standard errors of 0.1; in (b) that share is within 4.5
standard errors of 2 arccos(0.9)/pi = 0.287133."""
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from mhb.figlib import figure, style  # noqa: E402

import math  # noqa: E402

MASK = (1 << 64) - 1
N, K, W = 10 ** 5, 40, 0.05


class SplitMix64:
    def __init__(self, seed):
        self.s = seed & MASK

    def uniform(self):
        self.s = (self.s + 0x9E3779B97F4A7C15) & MASK
        z = self.s
        z = ((z ^ (z >> 30)) * 0xBF58476D1CE4E5B9) & MASK
        z = ((z ^ (z >> 27)) * 0x94D049BB133111EB) & MASK
        return ((z ^ (z >> 31)) >> 11) * 2.0 ** -53


def heights_normal(n):
    g, spare, out = SplitMix64(81), [], []
    while len(out) < n:
        z = []
        while len(z) < 3:
            if not spare:
                r = math.sqrt(-2 * math.log(1 - g.uniform()))
                t = 2 * math.pi * g.uniform()
                spare = [r * math.cos(t), r * math.sin(t)]
            z.append(spare.pop(0))
        rr = math.sqrt(z[0] ** 2 + z[1] ** 2 + z[2] ** 2)
        if rr > 0:
            out.append(z[2] / rr)
    return out


def heights_angles(n):
    g, out = SplitMix64(81), []
    for _ in range(n):
        th = math.pi * g.uniform()
        g.uniform()
        out.append(math.cos(th))
    return out


def hist(xs):
    c = [0] * K
    for x in xs:
        c[min(K - 1, int((x + 1) / W))] += 1
    return c


HA, HB = heights_normal(N), heights_angles(N)
CA, CB = hist(HA), hist(HB)
CHI = sum((k - N / K) ** 2 / (N / K) for k in CA)
assert CHI < 90, CHI
PA = sum(1 for x in HA if abs(x) > 0.9) / N
PB = sum(1 for x in HB if abs(x) > 0.9) / N
P0 = 2 * math.acos(0.9) / math.pi
assert abs(P0 - 0.287133) < 5e-7
assert abs(PA - 0.1) < 4.5 * math.sqrt(0.09 / N)
assert abs(PB - P0) < 4.5 * math.sqrt(P0 * (1 - P0) / N)
YMAX = 2.2
TCUT = math.sqrt(1 - (1 / (YMAX * math.pi)) ** 2)

ALT = ("Two histograms of the height of points on the sphere, from minus 1 to 1. Left: the bars are flat at "
       "the height one half, the line of the uniform density. Right: the bars are low in the middle, near 0.32, "
       "and rise sharply to about 2 at both ends, along a U shaped curve.")


@figure("c13-rvgn-sphere", size=(4.25, 2.2), panels=2, aspect="auto", alt=ALT)
def draw(a, b):
    for cv, cnt in ((a, CA), (b, CB)):
        cv.axes(-1, 1, 0, YMAX, xlabel="t", ylabel="", xticks=[-1, 0, 1], yticks=[0.5, 1, 2], over=0.08,
                origin=(-1, 0), zero="")
        for i, k in enumerate(cnt):
            x0, h = -1 + i * W, k / (N * W)
            box = [(x0, 0), (x0 + W, 0), (x0 + W, h), (x0, h)]
            cv.region(box, color="series1", k=0.55)
            cv.polygon(box, color="ink", width=0.3)
    a.segment((-1, 0.5), (1, 0.5), color="series2", width=style.CURVE)
    b.function(lambda t: 1 / (math.pi * math.sqrt(1 - t * t)), -TCUT, TCUT, color="series2", width=style.CURVE)
