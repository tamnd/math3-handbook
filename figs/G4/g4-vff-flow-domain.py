"""G4, Chapter 5, fig:vff-flow-domain.

Two panels in the (t, x)-plane. (a) The field d/dx on the open interval M = (0, 1). Its flow theta_t(x) = x + t is
defined while x + t stays in (0, 1), so the flow domain is the open band -x < t < 1 - x over M. (b) The field
x^2 d/dx on R, with the flow theta_t(x) = x / (1 - tx). Its flow domain is the open set tx < 1, the region between
the two branches of the hyperbola tx = 1. In each panel the segment over one point x is the maximal interval of the
integral curve through x.

The program checks the formulas: theta_0 = id, the group law theta_s(theta_t(x)) = theta_{s+t}(x) at sample points
of the domain where both sides are defined, and that each flow is the integral curve, by a central difference.
"""

import numpy as np

from mhb.figlib import FULL, figure
from mhb.figlib.tikz import BACK, tint


def th1(t, x):
    return x + t


def th2(t, x):
    return x / (1 - t * x)


for th, X, ok in ((th1, lambda x: 1.0, lambda t, x: 0 < x + t < 1), (th2, lambda x: x * x, lambda t, x: t * x < 1)):
    for x in (0.2, 0.5, 0.8):
        assert th(0, x) == x
        for t in np.linspace(-0.15, 0.15, 7):
            for s in np.linspace(-0.15, 0.15, 7):
                if ok(t, x) and ok(s, th(t, x)) and ok(s + t, x):
                    assert abs(th(s, th(t, x)) - th(s + t, x)) < 1e-12
            if ok(t, x):
                d = (th(t + 1e-6, x) - th(t - 1e-6, x)) / 2e-6
                assert abs(d - X(th(t, x))) < 1e-6
ALT = ("Two panels with t across and x upward. On the left, a slanted band between two parallel lines, over the "
       "heights from 0 to 1, with one horizontal segment across the band. On the right, the region between the two "
       "branches of a hyperbola, which contains both axes, with one horizontal segment from the left edge to the "
       "upper branch.")


@figure("g4-vff-flow-domain", size=(FULL, 2.3), panels=2, share=False, alt=ALT)
def flow_domain(a, b):
    a.view(-1.4, 1.4, -0.25, 1.3)
    # the tint goes on the back layer before the axes, so that the axes stay visible over it
    a.path([(0, 0), (1, 0), (0, 1), (-1, 1)], color=None, closed=True, fill=tint("series3", 0.75), layer=BACK)
    a.axes(-1.2, 1.2, 0, 1.05, xlabel="t", ylabel="x", xticks=[-1, 1], yticks=[1], yticklabels=[""])
    a.label((0, 1), "1", pos="above right", size="footnotesize", gap=2.6)
    a.segment((0, 0), (1, 0), color="series3", width=0.8)
    a.segment((-1, 1), (0, 1), color="series3", width=0.8)
    a.segment((0, 0), (-1, 1), color="series3", width=0.8, dash="dashed")
    a.segment((1, 0), (0, 1), color="series3", width=0.8, dash="dashed")
    a.segment((-0.35, 0.35), (0.65, 0.35), color="series1", width=1.4)
    a.point((0, 0.35), "x", pos="above left", r=1.4)
    a.label((0.75, 0.6), r"\mathcal{D}", pos="center")
    b.view(-3.3, 3.3, -3.3, 3.4)
    ts = np.linspace(1 / 3.0, 3.0, 120)
    upper = [(t, 1 / t) for t in ts]
    lower = [(-t, -1 / t) for t in ts]
    b.path([(-3, 3)] + upper + [(3, -3)] + lower, color=None, closed=True, fill=tint("series3", 0.75), layer=BACK)
    b.axes(-3, 3, -3, 3, xlabel="t", ylabel="x", xticks=[-2, 2], yticks=[-2, 2], yticklabels=["", "2"])
    b.label((0, -2), "-2", pos="right", size="footnotesize", gap=2.6)
    b.path(upper, color="series3", width=0.8, dash="dashed")
    b.path(lower, color="series3", width=0.8, dash="dashed")
    b.segment((-3, 0.8), (1 / 0.8, 0.8), color="series1", width=1.4)
    b.point((0, 0.8), "x", pos="above left", r=1.4)
    b.label((1.9, 1.9), "tx = 1", pos="above right", size="footnotesize")
