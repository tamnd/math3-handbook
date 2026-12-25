"""G9, Chapter 2, fig:trnv-stability. Near values do not mean near derivatives.

Graphs over [0, 2 pi]: (a) f(x) = x with the strip |y - x| < 0.45; (b) x + (2/8) sin 8x, which stays in the strip and has
the derivative 1 + 2 cos 8x with zeros; (c) x + 0.25 sin 1.5x, which stays in the strip and has a positive derivative. The
program checks these statements at 20001 points.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure

E = 0.45
TOP = 2 * math.pi
XS = np.linspace(0, TOP, 401)


def turns(x):
    return x + 0.25 * np.sin(8 * x)


def tame(x):
    return x + 0.25 * np.sin(1.5 * x)


FINE = np.linspace(0, TOP, 20001)
for h in (turns, tame):
    assert np.abs(h(FINE) - FINE).max() < E
assert np.count_nonzero(np.diff(np.sign(np.diff(turns(FINE))))) == 16
assert np.diff(tame(FINE)).min() > 0

ALT = ("Three panels with a rising diagonal strip. In the first, a straight line runs along the middle of the strip. In the "
       "second, a wavy curve in the strip goes up and down many times. In the third, a slightly bent curve in the strip "
       "rises all the way.")


@figure("g9-trnv-stability", size=(FULL, 1.95), panels=3, alt=ALT)
def stability(*panels):
    for ax, h in zip(panels, (lambda x: x, turns, tame)):
        ax.view(-0.4, TOP + 0.4, -0.75, TOP + 0.75)
        ax.region([(0, -E), (TOP, TOP - E), (TOP, TOP + E), (0, E)], color="series2", k=0.75)
        ax.path([(0, -0.7), (0, TOP + 0.6)], color="muted", width=0.5)
        ax.path([(-0.3, 0), (TOP + 0.3, 0)], color="muted", width=0.5)
        if ax is not panels[0]:
            ax.path([(0, 0), (TOP, TOP)], color="muted", width=0.5, dash="dashed")
        ax.curve(list(zip(XS, h(XS))), color="series1")
