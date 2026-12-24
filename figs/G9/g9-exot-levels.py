"""G9, Chapter 10, fig:exot-levels. The levels of f in the two charts.

(a) f = y / sqrt(1 + x^2) with x = |u| and y = Re v. (b) f = s / sqrt(1 + s^2 + r^2) with s = Re u'' and r = |Im u''|. The program checks
that all points of a curve have the same value.
"""

import numpy as np

from mhb.figlib import FULL, figure
from mhb.figlib.tikz import tint

LEVELS = [-0.8, -0.6, -0.4, -0.2, 0.0, 0.2, 0.4, 0.6, 0.8]
X, S, R = 3.0, 2.6, 2.4                                         # the ends of the axes
KX, KY = 0.85, 1.2                                              # the scale in (a)

ALT = ("Two panels with nine level curves each. In the first one a rectangle has the critical points at its upper and lower left corners. The "
       "level 0 is a horizontal line, the curves above it bend up and the curves below it bend down. In the second one the curves start on "
       "the horizontal axis. The level 0 is vertical, and the others lean to the left or to the right, away from it.")


def colour(c):
    return "series1" if c > 0 else "series2" if c < 0 else "ink"


@figure("g9-exot-levels", size=(FULL, 2.3), panels=2, share=True, ratios=(3.6, 5.8), alt=ALT)
def levels(a, b):
    a.view(-0.65, KX * X + 0.5, -1.65, 1.6)
    a.path([(0, -KY), (KX * X, -KY), (KX * X, KY), (0, KY)], color="muted", width=0.5, closed=True, fill=tint("muted", 0.95))
    for c in LEVELS:
        end = X if c == 0 else min(X, np.sqrt(1 / c**2 - 1))
        x = np.linspace(0, end, 61)
        y = c * np.sqrt(1 + x * x)
        assert np.allclose(y / np.sqrt(1 + x * x), c) and abs(y).max() <= 1 + 1e-9
        a.path(np.stack([KX * x, KY * y], axis=1), color=colour(c), width=1.4 if c == 0 else 0.9)
    a.arrow((0, -KY), (KX * X + 0.25, -KY), color="ink", width=0.6)
    a.arrow((0, -KY), (0, KY + 0.32), color="ink", width=0.6)
    a.label((KX * X, -KY), "|u|", pos="below", gap=4)
    a.label((0, KY + 0.3), r"\operatorname{Re} v", pos="right", gap=4)
    for s in (-1, 1):
        a.point((0, s * KY), color="ink", r=2.2)
        a.label((0, s * KY), "1" if s > 0 else "-1", pos="left", gap=4)
    a.label((0, 0), "0", pos="left", gap=4)
    y0 = -KY
    b.view(-S - 0.35, S + 0.55, -1.65, 1.6)
    k = 0.95
    b.path([(-S, y0), (S, y0), (S, y0 + k * R), (-S, y0 + k * R)], color="muted", width=0.5, closed=True, fill=tint("muted", 0.95))
    for c in LEVELS:
        r = np.linspace(0, R, 81)
        s = c * np.sqrt((1 + r * r) / (1 - c * c))
        assert np.allclose(s / np.sqrt(1 + s * s + r * r), c)
        keep = abs(s) <= S
        b.path(np.stack([s[keep], y0 + k * r[keep]], axis=1), color=colour(c), width=1.4 if c == 0 else 0.9)
        if c in (-0.8, -0.4, 0.0, 0.4, 0.8):
            b.label((s[0], y0), f"{c:g}", pos="below", gap=3, size="scriptsize", color=colour(c))
    b.arrow((-S, y0), (S + 0.3, y0), color="ink", width=0.6)
    b.label((S - 0.05, y0), "\\operatorname{Re} u''", pos="below", gap=4)
    b.arrow((-S, y0), (-S, y0 + k * R + 0.3), color="ink", width=0.6)
    b.label((-S, y0 + k * R + 0.28), "|\\operatorname{Im} u''|", pos="right", gap=4)
