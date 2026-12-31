"""C13, Chapter 4, fig:imps-weights. The log10 of the weight w = pi/q for the target N(0, 1) and the proposals
q = N(0, 2), with w = sqrt(2) e^(-x^2/4), and q = N(0, 0.4), with w = sqrt(0.4) e^(3 x^2/4), for x in [-4, 4], with
a dashed line at w = 1. Checked against the densities, and w(4) = 1.0294e5 for N(0, 0.4)."""
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from mhb.figlib import FULL, figure, style  # noqa: E402

import math  # noqa: E402

import numpy as np  # noqa: E402


def normal(x, v):
    return math.exp(-x * x / (2 * v)) / math.sqrt(2 * math.pi * v)


def wide(x):
    return math.sqrt(2) * math.exp(-x * x / 4)


def narrow(x):
    return math.sqrt(0.4) * math.exp(0.75 * x * x)


XS = np.linspace(-4, 4, 161)
for x in XS:
    assert abs(wide(x) - normal(x, 1) / normal(x, 2)) < 1e-12 * max(1, wide(x))
    assert abs(narrow(x) / (normal(x, 1) / normal(x, 0.4)) - 1) < 1e-12
assert abs(narrow(4) / 1.0294e5 - 1) < 1e-4 and max(wide(x) for x in XS) <= math.sqrt(2) + 1e-12

ALT = ("A plot of two weight functions on a log scale from 10 to the minus 2 to 10 to the 5, for x from -4 to 4. "
       "The weight for N(0, 2) is a low hump with its top 1.41 at 0. The weight for N(0, 0.4) is a valley with "
       "its bottom 0.63 at 0, and it rises past 10 to the 5 at x = 4 and -4. A dashed line marks w = 1.")


@figure("c13-imps-weights", size=(FULL, 3.0), aspect="auto", alt=ALT)
def draw(c):
    c.axes(-4, 4, -2, 5.2, xlabel="x", ylabel="w", xticks=range(-4, 5), yticks=range(-2, 6),
           yticklabels=[f"10^{{{j}}}" for j in range(-2, 6)], origin=(-4, -2), over=0.25)
    c.segment((-4, 0), (4, 0), color="muted", width=style.CTRL, dash="dashed")
    c.curve([(x, math.log10(wide(x))) for x in XS], color="series1")
    c.curve([(x, math.log10(narrow(x))) for x in XS], color="series2")
    c.label((2.6, math.log10(wide(2.6))), r"q = \mathcal{N}(0, 2)", pos="below left", color="series1",
            size="footnotesize")
    c.label((2.9, math.log10(narrow(2.9))), r"q = \mathcal{N}(0, 0.4)", pos="right", color="series2",
            size="footnotesize")
