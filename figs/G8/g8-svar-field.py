"""G8, Chapter 7, fig:svar-field.

The field V = sin(pi t/L) E along a segment of the length L = 5, drawn at t = L k/12, and the curve at the height 0.3 sin(pi t/L). The
unit of the field is drawn with the length 1.1, and the field E at the time t = 0 is drawn thin.
"""

import math

import numpy as np

from mhb.figlib import figure

L, UNIT, S = 5.0, 1.1, 0.3
ALT = ("A horizontal line with vertical arrows on it. The arrows are longest in the middle and get shorter to both ends. A dashed "
       "curve runs low over the line and joins its ends.")


@figure("g8-svar-field", size=(5.05, 1.6), alt=ALT)
def picture(ax):
    ax.path([(0, 0), (L, 0)], color="ink", width=1.4)
    for k in range(1, 12):
        t = L * k / 12
        ax.arrow((t, 0), (t, UNIT * math.sin(math.pi * t / L)), color="series1", width=0.9)
    ax.arrow((0, 0), (0, UNIT), color="muted", width=0.7)
    ax.label((0, UNIT), "E(0)", pos="left", color="muted", size="footnotesize")
    ax.path([(t, S * math.sin(math.pi * t / L)) for t in np.linspace(0, L, 61)], color="series2", width=1.3, dash="dashed")
    ax.label((L / 2, UNIT), "V", pos="above", color="series1")
    ax.label((L * 0.955, 0.12), r"\exp(sV)", pos="above right", color="series2", size="footnotesize", gap=2)
    ax.point((0, 0), "t = 0", pos="below", r=1.7)
    ax.point((L, 0), "t = L", pos="below", r=1.7)
    ax.label((L / 2, 0), r"\gamma", pos="below")
