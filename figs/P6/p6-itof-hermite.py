"""P6, Chapter 3, fig:itof-hermite. The space-time martingales B_t^2 - t and B_t^3 - 3t B_t on four paths.

Four paths on [0, 2] with 1000 steps from numpy's default generator with the seed 41. (a) B_t^2 - t with the dashed
lower bound -t. (b) B_t^3 - 3t B_t. The program checks the bound and that the values stay in the frames.
"""

import numpy as np
from mhb.figlib import FULL, figure

from _itof import paths, thin

T = np.linspace(0, 2, 1001)
P = paths(np.random.default_rng(41), 4, 1000, 2.0)
H2 = P * P - T
H3 = P ** 3 - 3 * T * P

assert np.all(H2 >= -T - 1e-12)
assert -2.1 < H2.min() and H2.max() < 2 and -6 < H3.min() and H3.max() < 6

ALT = ("Two panels with four ragged paths each, all starting at 0 at the time 0. In the first one the paths of B "
       "squared minus t stay above a dashed straight line that falls from 0 to -2, and they range between about -2 "
       "and 1.4. In the second one the paths of B cubed minus 3 t B spread out more, between about -5.5 and 5.3.")

COLORS = ("series1", "series2", "series3", "series4")


@figure("p6-itof-hermite", size=(FULL, 2.2), panels=2, share=False, aspect="auto", alt=ALT)
def hermite(a, b):
    a.axes(0, 2, -2.1, 2, xlabel="t", ylabel="", xticks=[1, 2], yticks=[-2, -1, 1, 2], over=0.08, origin=(0, -2.1),
           zero="")
    a.path([(0, 0), (2, 0)], color="muted", width=0.3)
    a.path([(0, 0), (2, -2)], color="ink", width=0.7, dash="dashed")
    for p, color in zip(H2, COLORS):
        a.curve(thin(T, p, 250), color=color, width=0.45)
    b.axes(0, 2, -6, 6, xlabel="t", ylabel="", xticks=[1, 2], yticks=[-4, -2, 2, 4], over=0.08, origin=(0, -6),
           zero="")
    b.path([(0, 0), (2, 0)], color="muted", width=0.3)
    for p, color in zip(H3, COLORS):
        b.curve(thin(T, p, 250), color=color, width=0.45)
