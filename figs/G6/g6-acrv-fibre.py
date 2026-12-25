"""G6, Chapter 8, fig:acrv-fibre. The three points of a function of degree 3 over a value t.

The surface is drawn as the real curve t = h^3 - h above the line of the values t. Over t there are three points p_1, p_2, p_3. At the value t_0 = 2/(3 sqrt(3)) two sheets meet. The
program checks that the three values h are real and different and that their sum is 0, the coefficient of h^2.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure


def f(h):
    return h ** 3 - h


T, T0 = 0.12, 2 / (3 * math.sqrt(3))
ROOTS = sorted(np.roots([1, 0, -1, -T]).real, reverse=True)
assert all(abs(f(h) - T) < 1e-9 for h in ROOTS) and ROOTS[0] - ROOTS[1] > 0.1 and ROOTS[1] - ROOTS[2] > 0.1
assert abs(sum(ROOTS)) < 1e-9 and abs(f(-1 / math.sqrt(3)) - T0) < 1e-12
BASE = -2.0

ALT = ("An S-shaped accent curve with three parts above a horizontal line. A dashed vertical line over the point t of "
       "the line meets the curve in p1, p2, p3 from top to bottom. A second dashed line over t0 touches the curve "
       "where two parts meet.")


@figure("g6-acrv-fibre", size=(FULL * 0.72, 2.3), alt=ALT)
def plot(c):
    hs = np.linspace(-1.36, 1.36, 241)
    c.path([(2.2 * f(h), h) for h in hs], color="accent", width=1.4)
    c.segment((-2.6, BASE), (2.6, BASE), color="ink", width=0.8)
    x, x0 = 2.2 * T, 2.2 * T0
    c.segment((x, BASE), (x, 1.5), color="muted", width=0.6, dash="dashed")
    c.segment((x0, BASE), (x0, -1 / math.sqrt(3)), color="muted", width=0.6, dash="dashed")
    c.point((x, BASE), "t", pos="below", r=1.8, size="footnotesize")
    c.point((x0, BASE), "t_0", pos="below", r=1.8, size="footnotesize")
    for k, (h, pos) in enumerate(zip(ROOTS, ("above left", "above right", "below left"))):
        c.point((x, h), f"p_{k + 1}", pos=pos, r=2.0, size="footnotesize", gap=4)
    c.point((x0, -1 / math.sqrt(3)), r=1.8, hollow=True)
    c.label((-2.2, -1.36), "X", pos="above", size="footnotesize", gap=8)
    c.label((-2.45, BASE), r"\mathbb{P}^1", pos="above", size="footnotesize")
    c.arrow((2.2, -0.3), (2.2, -1.75), color="ink", width=0.6)
    c.label((2.2, -1.0), "f", pos="right", size="footnotesize")
