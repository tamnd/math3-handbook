"""N20, Chapter 8, fig:curr-flat. Two ways to pay for the difference of two parallel segments.

(a) The rectangle as filling: the price is h + 2h. (b) Arcs of the radius 1 in place of the short sides: the price is
h + phi + sin(phi) with phi = 2 arcsin(h/2). The program checks this with the lengths and the area of the drawing.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure

H = 0.6
PHI = 2 * math.asin(H / 2)
a = np.linspace(-PHI / 2, PHI / 2, 81)
BEND = np.cos(a) - math.cos(PHI / 2)
LEFT = np.stack([BEND, H / 2 + np.sin(a)], axis=1)
RIGHT = np.stack([1 - BEND, H / 2 + np.sin(a)], axis=1)
B = np.concatenate([RIGHT, LEFT[::-1]])
x, y = B.T
area = (x * np.roll(y, -1) - y * np.roll(x, -1)).sum() / 2
length = 2 * np.hypot(*np.diff(LEFT, axis=0).T).sum()
assert np.isclose(area + length, H + PHI + math.sin(PHI), atol=1e-3) and area + length < 3 * H
ALT = ("Two panels. (a) A horizontal segment that runs to the right and a segment above it that runs to the left. The rectangle "
       "between them is shaded and its short sides are thick. (b) The same segments. Two arcs that bend inward join their ends, and "
       "the region between the arcs is shaded.")


@figure("n20-curr-flat", size=(FULL * 0.95, 1.75), panels=2, share=True, ratios=[1, 1], alt=ALT)
def draw(one, two):
    one.region([(0, 0), (1, 0), (1, H), (0, H)], color="light", k=0.6)
    two.region(B, color="light", k=0.6)
    one.segment((0, 0), (0, H), color="series2", width=1.5)
    one.segment((1, 0), (1, H), color="series2", width=1.5)
    two.path(LEFT, color="series2", width=1.5)
    two.path(RIGHT, color="series2", width=1.5)
    for c in (one, two):
        c.segment((0, 0), (1, 0), color="series1", width=1.5)
        c.segment((0, H), (1, H), color="series1", width=1.5)
        c.arrow((0.5, 0), (0.56, 0), color="series1", width=1.5)
        c.arrow((0.5, H), (0.44, H), color="series1", width=1.5)
        c.label((0.5, H / 2), "B", pos="center")
    one.label((0, H / 2), "h", pos="left", gap=4)
    one.label((1, H / 2), "A", pos="right", color="series2", gap=4)
    two.label((RIGHT[40][0], H / 2), "A", pos="right", color="series2", gap=5)
