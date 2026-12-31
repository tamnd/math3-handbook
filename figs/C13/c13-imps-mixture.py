"""C13, Chapter 4, fig:imps-mixture. (a) The densities pi = N(0, 1) (dashed), q = N(0, 0.4) (thin) and the defensive
mixture q_0.1 = 0.1 pi + 0.9 q (thick), for x in [-4, 4]. (b) The log10 of the weights pi/q and pi/q_0.1, with a
dotted line at 1/a = 10. Checked: pi/q_0.1 < 10 on the grid, and pi/q(4) = 1.0294e5."""
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from mhb.figlib import FULL, figure, style  # noqa: E402

import math  # noqa: E402

import numpy as np  # noqa: E402

AMIX = 0.1


def normal(x, v):
    return math.exp(-x * x / (2 * v)) / math.sqrt(2 * math.pi * v)


def target(x):
    return normal(x, 1)


def prop(x):
    return normal(x, 0.4)


def mix(x):
    return AMIX * target(x) + (1 - AMIX) * prop(x)


XS = np.linspace(-4, 4, 161)
assert all(target(x) / mix(x) < 1 / AMIX for x in XS)
assert abs(target(4) / prop(4) / 1.0294e5 - 1) < 1e-4
assert max(mix(x) for x in XS) < 0.62

ALT = ("Two panels. (a) Three bell curves for x from -4 to 4: the target N(0, 1) dashed, the narrow proposal "
       "N(0, 0.4) thin, and the mixture thick, which follows the proposal near 0 and the target in the tails. "
       "(b) The two weights on a log scale: the weight of the proposal rises past 10 to the 5 at x = 4 and -4, and "
       "the weight of the mixture flattens below the dotted line at 10.")


@figure("c13-imps-mixture", size=(FULL, 2.6), panels=2, aspect="auto", share=False, alt=ALT)
def draw(a, b):
    a.axes(-4, 4, 0, 0.7, xlabel="x", ylabel="", xticks=range(-4, 5, 2), yticks=[0, 0.2, 0.4, 0.6],
           origin=(-4, 0), over=0.3)
    a.curve([(x, target(x)) for x in XS], color="series1", width=style.VECTOR, dash="dashed")
    a.curve([(x, prop(x)) for x in XS], color="series2", width=style.CONSTR)
    a.curve([(x, mix(x)) for x in XS], color="series3", width=style.CURVE)
    a.label((1.6, target(1.6)), r"\pi", pos="above right", color="series1", size="footnotesize")
    a.label((0.75, prop(0.75)), "q", pos="right", color="series2", size="footnotesize")
    a.label((-0.75, mix(-0.75)), "q_{0.1}", pos="left", color="series3", size="footnotesize")
    b.axes(-4, 4, -0.5, 5.2, xlabel="x", ylabel="", xticks=range(-4, 5, 2), yticks=range(0, 6),
           yticklabels=[f"10^{{{j}}}" for j in range(0, 6)], origin=(-4, -0.5), over=0.3)
    b.segment((-4, 1), (4, 1), color="muted", width=style.CTRL, dash="dotted")
    b.curve([(x, math.log10(target(x) / prop(x))) for x in XS], color="series2", width=style.CONSTR)
    b.curve([(x, math.log10(target(x) / mix(x))) for x in XS], color="series3", width=style.CURVE)
    b.label((2.9, math.log10(target(2.9) / prop(2.9))), r"\pi / q", pos="right", color="series2",
            size="footnotesize")
    b.label((3.2, 1), r"\pi / q_{0.1}", pos="below", color="series3", size="footnotesize")
