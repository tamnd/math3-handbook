"""T3, Chapter 4, fig:anch-hurwitz. The Hurwitz zeta function on the real axis for a = 1, 3/4, 1/2 and 1/4.

The program checks zeta(0, a) = 1/2 - a, zeta(-1, a) = -B_2(a)/2 and zeta(s, 1/2) = (2^s - 1) zeta(s)."""

import math

import numpy as np

from _anch import hurwitz
from mhb.figlib import FULL, figure

CURVES = ((1, "series1", "solid"), (0.75, "series4", "dash dot"), (0.5, "series2", "dashed"),
          (0.25, "series3", "dotted"))
LOW, TOP = -6, 12
for a, _, _ in CURVES:
    assert abs(hurwitz([0], a)[0] - (0.5 - a)) < 1e-10
    assert abs(hurwitz([-1], a)[0] + (a * a - a + 1 / 6) / 2) < 1e-10
assert abs(hurwitz([2], 0.5)[0] - 3 * math.pi ** 2 / 6) < 1e-10
ALT = ("Four curves for sigma from -3 to 4 with a vertical dotted line at sigma = 1. To the left of the line all curves "
       "fall steeply towards it, and they are close to 0 for sigma below -1. At sigma = 0 dots mark the heights -1/2, "
       "-1/4, 0 and 1/4. To the right of the line the curves come down from above. The one for a = 1 tends to 1, the one "
       "for 3/4 stays near 3, and the ones for 1/2 and 1/4 rise again.")


def pieces(a):
    for lo, hi in ((-3, 0.999), (1.001, 4)):
        s = np.linspace(lo, hi, 900)
        y = hurwitz(s, a).real
        keep = (y > LOW) & (y < TOP)
        at = np.nonzero(keep)[0]
        assert len(at) and np.all(np.diff(at) == 1)
        yield list(zip(s[at][::4], y[at][::4])) + [(s[at][-1], y[at][-1])]


@figure("t3-anch-hurwitz", size=(FULL * 0.92, 2.7), aspect="auto", alt=ALT)
def hurwitz_figure(c):
    c.axes(-3, 4, LOW, TOP, xlabel=r"\sigma", ylabel="", xticks=[-3, -2, -1, 1, 2, 3, 4], yticks=[-5, 5, 10], over=0.25,
           zero="")
    c.construction((1, LOW), (1, TOP), dash="dotted")
    for a, color, dash in CURVES:
        for pts in pieces(a):
            c.curve(pts, color=color, dash=dash, width=1.2)
        c.point((0, 0.5 - a), color=color, r=1.6)
    for p, name, color in (((3.6, 2.0), "a = 1", "series1"), ((3.6, 4.6), r"\frac{3}{4}", "series4"),
                           ((3.0, 9.6), r"\frac{1}{2}", "series2"), ((1.95, 10.9), r"\frac{1}{4}", "series3")):
        c.label(p, name, pos="center", size="small", color=color)
