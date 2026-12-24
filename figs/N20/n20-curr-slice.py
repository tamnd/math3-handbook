"""N20, Chapter 8, fig:curr-slice. The disc, cut at x = r, and the length of the chord as a function of r.

The program checks that the integral of 2 (1 - r^2)^(1/2) over [-1, 1] is pi, and that arc and chord form a closed curve.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure

R0 = 0.38
S0 = math.sqrt(1 - R0**2)
A0 = math.atan2(S0, R0)
ARC = [(math.cos(t), math.sin(t)) for t in np.linspace(A0, 2 * math.pi - A0, 121)]
assert np.allclose(ARC[0], (R0, S0)) and np.allclose(ARC[-1], (R0, -S0))
mid = -1 + (np.arange(200000) + 0.5) / 100000
assert np.isclose((2 * np.sqrt(1 - mid**2)).mean() * 2, math.pi)
ALT = ("Two panels. (a) A disc cut by a vertical chord. The part on the left is shaded. Its arc runs counterclockwise and the chord "
       "runs up. The rest of the circle is dashed. (b) The graph of the length of the chord over r from minus one to one, half of an "
       "ellipse with the height two. The value at one r is marked.")


@figure("n20-curr-slice", size=(FULL * 0.95, 2.3), panels=2, share=False, ratios=[1, 1.1], alt=ALT)
def draw(one, two):
    one.region(ARC, color="series1", k=0.85)
    one.path(ARC, color="series1", width=1.4)
    one.arrow(ARC[60], ARC[62], color="series1", width=1.4)
    one.path([(math.cos(t), math.sin(t)) for t in np.linspace(-A0, A0, 61)], color="muted", width=0.8, dash="dashed")
    one.segment((R0, -S0), (R0, S0), color="series2", width=1.6)
    one.arrow((R0, 0.0), (R0, 0.1), color="series2", width=1.6)
    one.label((R0, S0), "(r, s)", pos="above right", gap=3)
    one.label((R0, -S0), "(r, -s)", pos="below right", gap=3)
    one.label((R0, -0.25), r"\langle T, f, r \rangle", pos="left", color="series2", gap=5)
    two.axes(-1, 1, 0, 2, xlabel="r", ylabel=r"\mathbf{M}", xticks=(-1, 1), yticks=(), over=0.3)
    x = np.sin(np.linspace(-math.pi / 2, math.pi / 2, 121))
    g = [(a, 2 * math.sqrt(max(0, 1 - a * a))) for a in x]
    two.region(g, color="series1", k=0.88)
    two.path(g, color="ink", width=1.2)
    two.segment((R0, 0), (R0, 2 * S0), color="series2", width=1.6)
    two.label((R0, 2 * S0), "2s", pos="above right", color="series2", gap=4)
