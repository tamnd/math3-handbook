"""G4, Chapter 11, fig:frb-flat-chart.

A flat chart. (a) The integral surfaces u = c exp(xy) of the planes du = yu dx + xu dy over the square
|x|, |y| <= 1, for c = 0.3, 0.6, 0.9, 1.2, 1.5. (b) The same surfaces in the chart (x, y, w) with w = u exp(-xy),
where they are the planes w = c. Both panels draw the third coordinate at half scale.

The program checks by central differences that each surface of (a) has the slopes u_x = yu and u_y = xu at the
grid points, and that w is constant, equal to c, on each of them.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure
from g4kit import Scene

CS = (0.3, 0.6, 0.9, 1.2, 1.5)
N = 8
XS = np.linspace(-1, 1, N + 1)
H = 1e-6
Z = 0.5
SURF = []
for c in CS:
    P = np.array([[[x, y, Z * c * math.exp(x * y)] for y in XS] for x in XS])
    for x in XS:
        for y in XS:
            u = c * math.exp(x * y)
            ux = (c * math.exp((x + H) * y) - c * math.exp((x - H) * y)) / (2 * H)
            uy = (c * math.exp(x * (y + H)) - c * math.exp(x * (y - H))) / (2 * H)
            assert abs(ux - y * u) < 1e-6 and abs(uy - x * u) < 1e-6
            assert abs(u * math.exp(-x * y) - c) < 1e-12
    SURF.append(P)
FLAT = [np.array([[[x, y, Z * c] for y in XS] for x in XS]) for c in CS]
COLS = ("series1", "series2", "series3", "series4", "series1")
ALT = ("Two panels in space over a square. On the left, five stacked curved sheets, each bent like a saddle "
       "and the upper ones bent more, never touching each other. On the right, the same five sheets flattened "
       "into five parallel horizontal planes.")


def axes(s, o=(-1.3, -1.3, 0.0), L=(0.5, 0.5, 0.5)):
    o = np.asarray(o, float)
    for k, name in enumerate(s.names):
        e = np.zeros(3)
        e[k] = L[k]
        s.arrow(o, o + e, color="muted", width=0.5)
        s.ax.label(o + 1.25 * e, name, pos="center", color="muted", size="footnotesize")


@figure("g4-frb-flat-chart", size=(FULL, 2.6), panels=2, view=(-50, 20), share=False, alt=ALT)
def flat_chart(a, b):
    for ax, surfs, names in ((a, SURF, "xyu"), (b, FLAT, "xyw")):
        s = Scene(ax)
        s.names = names
        axes(s)
        for P, col in zip(surfs, COLS):
            s.surface(P, color=col, edge=col, width=0.08, k=(0.55, 0.85), opacity=0.8)
        s.draw()
    for c in CS:
        b.label(np.array([1.0, 1.0, Z * c]), f"w = {c}", pos="right", size="scriptsize", color="muted")
