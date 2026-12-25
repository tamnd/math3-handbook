"""G9, Chapter 2, fig:trnv-opening. A parabola and three lines, and the number of common points.

Panels (a) to (c): y = x^2 with the lines y = 1/2, y = 0 and y = -1/2, and the common points. Panel (d): the number of
points of {x^2 = c} as a function of c. The program checks the common points and counts the sign changes of x^2 - c.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure

XS = np.linspace(-1.2, 1.2, 121)
MEET = {0.5: [-math.sqrt(0.5), math.sqrt(0.5)], 0.0: [0.0], -0.5: []}
GRID = np.linspace(-2, 2, 4000)
for c, xs in MEET.items():
    assert all(abs(x * x - c) < 1e-12 for x in xs)
    if c != 0:
        assert np.count_nonzero(np.diff(np.sign(GRID ** 2 - c))) == len(xs)

ALT = ("Four panels. In the first three, a parabola with a horizontal line. The line cuts the parabola in two points, touches "
       "it at its lowest point, or passes below it. In the fourth, a graph with the values 0 to the left of zero and 2 to "
       "the right of zero, and a single dot at height 1 over zero.")


@figure("g9-trnv-opening", size=(FULL, 1.6), panels=4, share=False, alt=ALT)
def opening(*panels):
    for c, ax in zip((0.5, 0.0, -0.5), panels):
        ax.view(-1.3, 1.3, -0.8, 1.6)
        ax.segment((-1.3, c), (1.3, c), color="series2", width=1.2)
        ax.curve(list(zip(XS, XS ** 2)), color="series1")
        for x in MEET[c]:
            ax.point((x, c), color="ink")
    d = panels[3]
    d.view(-1.3, 1.3, -0.45, 1.95)
    s = 0.62
    d.path([(-1.15, 0), (1.2, 0)], color="muted", width=0.6, arrow="->")
    d.path([(0, -0.1), (0, 1.55)], color="muted", width=0.6, arrow="->")
    d.segment((-1.1, 0), (-0.05, 0), color="series1", width=1.6)
    d.segment((0.05, 2 * s), (1.1, 2 * s), color="series1", width=1.6)
    d.point((0, 0), color="series1", hollow=True)
    d.point((0, 2 * s), color="series1", hollow=True)
    d.point((0, s), color="series1")
    for k in (1, 2):
        d.label((-0.04, k * s), str(k), pos="left", size="footnotesize", gap=3)
    d.label((1.2, 0), "c", pos="below", size="footnotesize", gap=3)
    d.label((0, 0), "0", pos="below", size="footnotesize", gap=3.5)
