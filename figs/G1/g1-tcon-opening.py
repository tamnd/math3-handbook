"""G1, Chapter 4, fig:tcon-opening. The topologist's sine curve and its two path components.

The graph G of sin(1/x) for 0 < x <= 1 is drawn in the accent colour, sampled in u = 1/x so that the waves near 0
keep their shape, and the segment J = {0} x [-1, 1] in ink. The program checks the step of the proof of N3,
prop:mcon-sine-curve: for y in [-1, 1] and theta = arcsin y, the points x_k = 1/(theta + 2 pi k) of G have
sin(1/x_k) = y, so each point (0, y) of J is a limit of points of G. The x-axis is stretched by SX.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure

for y in (-1.0, -0.3, 0.0, 0.8, 1.0):
    th = math.asin(y)
    xs = [1 / (th + 2 * math.pi * k) for k in range(1, 50)]
    assert all(abs(math.sin(1 / x) - y) < 1e-9 for x in xs) and xs[-1] < 0.004
SX = 3.6                                   # the drawn length of the unit on the x-axis
U = np.concatenate([np.linspace(1.0, 40.0, 700), np.linspace(40.0, 160.0, 2000)])
GRAPH = [(SX / u, math.sin(u)) for u in U]
ALT = ("The graph of sin(1/x) for x between 0 and 1, drawn in colour: a wave that oscillates between -1 and 1 faster "
       "and faster as x approaches 0 from the right, so that near the left edge it fills a band. Along the left edge "
       "a dark vertical segment from -1 to 1, labelled J; the wave is labelled G.")


@figure("g1-tcon-opening", size=(FULL * 0.85, 2.0), alt=ALT)
def opening(c):
    c.view(-0.35, SX + 0.2, -1.3, 1.3)
    c.segment((-0.2, 0), (SX + 0.15, 0), color="light", width=0.4)
    c.path(GRAPH, color="accent", width=0.6)
    c.segment((0, -1), (0, 1), color="ink", width=1.6)
    c.point((0, 1), r=1.5)
    c.point((0, -1), r=1.5)
    c.label((0, 0.35), "J", pos="left", size="footnotesize", gap=4)
    c.label((SX * 0.72, math.sin(1 / 0.72)), "G", pos="above", size="footnotesize", color="accent", gap=4)
    c.label((SX, 0), "1", pos="below", size="footnotesize", gap=3)
    c.segment((SX, -0.06), (SX, 0.06), color="ink", width=0.5)
