"""N15, Chapter 2, fig:hart-support. The support of the form f, the lines that miss it, and a hole.

The program checks that the vertical lines on the right do not meet the support and that the hole lies inside it.
"""

import numpy as np

from mhb.figlib import WIDE, figure

t = np.linspace(0, 2 * np.pi, 181)
RAD = 1.0 + 0.12 * np.cos(2 * t + 0.5) + 0.07 * np.sin(3 * t)
OUTER = np.column_stack([1.45 * RAD * np.cos(t), 0.95 * RAD * np.sin(t)]) + [-0.55, 0]
HOLE = np.column_stack([0.52 * np.cos(t), 0.34 * np.sin(t)]) + [-0.6, 0.02]
LINES = (1.45, 1.8, 2.15)
assert OUTER[:, 0].max() < LINES[0] - 0.2
assert np.hypot(*((HOLE - [-0.55, 0]) / [1.45, 0.95]).T).max() < 0.5 < RAD.min()
BOX = (-2.6, 2.6, -1.45, 1.45)

ALT = ("A light rectangle with the axes z and w. In it lies a darker ring-shaped region, the support of f, with a small "
       "white hole. Three vertical lines on the right run from the lower edge to the upper edge and miss the region. The "
       "light part around the region has the label u = 0. The hole has a question mark.")


@figure("n15-hart-support", size=(WIDE * 0.9, 2.4), alt=ALT)
def support(c):
    x0, x1, y0, y1 = BOX
    c.view(x0 - 0.3, x1 + 0.35, y0 - 0.35, y1 + 0.1)
    c.region([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], k=0.9)
    c.path(OUTER, closed=True, color="accent", width=1.1, fill="accent!50")
    c.path(HOLE, closed=True, color="accent", width=1.1, fill="white")
    for x in LINES:
        c.segment((x, y0), (x, y1), color="ink", width=0.9, dash="dashed")
    c.arrow((x0, y0), (x1 + 0.1, y0), color="muted", width=0.7)
    c.arrow((x0, y0), (x0, y1 + 0.05), color="muted", width=0.7)
    c.label((x1, y0), "z", pos="below", size="footnotesize")
    c.label((x0, y1 - 0.1), "w", pos="left", size="footnotesize")
    c.label((-0.6, 0.02), "?", pos="center", size="footnotesize")
    c.label((-0.6, -0.63), r"\operatorname{supp} f", pos="center", size="footnotesize")
    c.label((-2.12, 1.15), "u = 0", pos="center", size="footnotesize")
