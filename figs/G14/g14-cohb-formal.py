"""G14, Chapter 8, fig:cohb-formal. A fibre and its first thickenings over the powers of the maximal ideal."""

import numpy as np

from mhb.figlib import figure

ALT = ("A curved vertical fibre X_1 in a surface X, inside two bands of growing width with the labels X_2 and X_3. "
       "Below lies the line Y with the point y under the fibre and two short bars around it, one inside the other. An "
       "arrow f goes down from X to Y.")
s = np.linspace(0, 1, 60)
BASE = -1.1


def curve(d):
    return np.stack([0.35 * np.sin(2 * np.pi * s) + d, 3.0 * s], axis=1)


@figure("g14-cohb-formal", size=(3.9, 2.9), alt=ALT)
def formal(c):
    c.region([(-2.6, 0), (2.6, 0), (2.6, 3.0), (-2.6, 3.0)], color="muted", k=0.95, edge="muted", width=0.7)
    for d, k in ((0.75, 0.85), (0.38, 0.65)):
        c.region(np.concatenate([curve(-d), curve(d)[::-1]]), color="series1", k=k)
        c.segment((-d, BASE), (d, BASE), color="series1", width=5.0 if d < 0.5 else 2.6)
    c.polyline(curve(0), color="series1", width=2.0)
    c.segment((-2.6, BASE), (2.6, BASE), color="ink", width=0.9)
    c.point((0, BASE), color="ink", r=2.6)
    c.label((0, BASE - 0.15), "y", pos="below", size="small")
    c.label((2.7, BASE), "Y", pos="right", size="small")
    c.label((2.7, 2.7), "X", pos="right", size="small")
    c.arrow((2.0, -0.15), (2.0, BASE + 0.18), width=0.9)
    c.label((2.05, 0.5 * BASE), "f", pos="right", size="small")
    for d, m in ((0, 1), (0.38, 2), (0.75, 3)):
        c.label((d + (0.0 if m == 1 else 0.02), 3.05), f"X_{m}", pos="above", size="footnotesize", color="series1")
