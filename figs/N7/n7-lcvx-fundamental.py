"""N7, Chapter 12, fig:lcvx-fundamental. The fundamental solutions of the Laplacian in the plane and in space.

Left: the level curves E_2 = c of E_2(x) = log|x| / (2 pi) for c = -0.2, -0.1, 0 and 0.1, circles of the radii
exp(2 pi c). Right: E_2 and E_3(x) = -1/(4 pi |x|) along a line through 0, for 0.05 <= |x| <= 2, cut at -1.6. The
program checks that both are radial solutions of e'' + (d - 1) e'/r = 0 by finite differences, for d = 2 and 3.
"""

import math

from mhb.figlib import FULL, figure

LEVELS = (-0.2, -0.1, 0.0, 0.1)
RADII = [math.exp(2 * math.pi * c) for c in LEVELS]
YMIN = -1.6


def e2(r):
    return math.log(r) / (2 * math.pi)


def e3(r):
    return -1 / (4 * math.pi * r)


for _f, _d in ((e2, 2), (e3, 3)):
    for _r in (0.3, 0.7, 1.5):
        _h = 1e-4
        _dd = (_f(_r + _h) - 2 * _f(_r) + _f(_r - _h)) / _h ** 2
        _d1 = (_f(_r + _h) - _f(_r - _h)) / (2 * _h)
        assert abs(_dd + (_d - 1) * _d1 / _r) < 1e-5
assert abs(RADII[2] - 1) < 1e-15 and 0.28 < RADII[0] < 0.29 and 1.8 < RADII[3] < 1.9

ALT = ("Two panels. Left: four circles about the origin of the plane, of radii about 0.28, 0.53, 1 and 1.87; "
       "they are closer together near the origin. Right: two curves over a line through 0, both symmetric "
       "about 0 and both falling towards minus infinity as the point approaches 0. One is a logarithm, which "
       "is 0 at distance 1 and grows slowly; the other is minus a constant over the distance, which stays "
       "negative, tends to 0 far out, and falls more steeply near 0.")


@figure("n7-lcvx-fundamental", size=(FULL, 2.1), panels=2, share=False, ratios=(1, 1.5), aspect="equal", alt=ALT)
def fundamental(a, b):
    a.axes(-2.1, 2.1, -2.1, 2.1, xlabel="x_1", ylabel="x_2", xticks=[-1, 1], yticks=[-1, 1], origin=(0, 0),
           over=0.2, zero="", halo=True)
    for r in RADII:
        a.circle((0, 0), r, color="series1", width=0.8)
    b.axes(-2, 2, YMIN, 0.25, xlabel="x", ylabel="", xticks=[-1, 1], yticks=[-1.5, -1, -0.5],
           origin=(0, 0), over=0.15, zero="", halo=True)
    for s in (-1, 1):
        lo, hi = (0.05, 2) if s > 0 else (-2, -0.05)
        b.function(lambda x: e2(abs(x)), lo, hi, n=300, color="series1")
        b.function(lambda x: max(e3(abs(x)), YMIN), lo, hi, n=300, color="series2", dash="dashed")
    b.label((1.6, e2(1.6)), "E_2", pos="above", size="scriptsize", color="series1", gap=2)
    b.label((1.6, e3(1.6)), "E_3", pos="below", size="scriptsize", color="series2", gap=2)
