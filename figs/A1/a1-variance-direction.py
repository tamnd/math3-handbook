"""A1, Chapter 14, fig:variance-direction. The variance of the five points along each direction.

(a) The centred five points and the curve of the points +-(w^T S w / 3) w for w = (cos t, sin t), with
S = [[5, 4], [4, 5]]: the curve reaches 3 along (1, 1) and 1/3 along (-1, 1). (b) The graph of
w^T S w = 5 + 4 sin 2t for t from 0 to 180 degrees, with the largest value 9 at 45 degrees and the least value 1 at
135 degrees. The method: the program checks w^T S w = 5 + 4 sin 2t on a grid of angles.
"""

import math

import numpy as np
from c14kit import FIVE, pca

from mhb.figlib import FULL, figure, style

M, S, LAM, W, _ = pca(FIVE)
XC = FIVE - M
T = np.linspace(0, math.pi, 181)
V = [np.array([math.cos(t), math.sin(t)]) @ S @ np.array([math.cos(t), math.sin(t)]) for t in T]
assert np.allclose(V, 5 + 4 * np.sin(2 * T))
assert np.isclose(max(V), 9) and np.isclose(min(V), 1) and np.argmax(V) == 45 and np.argmax(-np.array(V)) == 135
PEANUT = [(v / 3 * math.cos(t), v / 3 * math.sin(t)) for t, v in zip(T, V)]
PEANUT += [(-x, -y) for x, y in PEANUT]
ALT = ("Left: five points around the origin and a closed curve shaped like a peanut, long along the line y = x, "
       "where it reaches distance 3, and pinched along y = -x, where it reaches distance one third. Right: a wave "
       "that starts at 5 at angle 0, rises to 9 at 45 degrees, falls to 1 at 135 degrees and returns to 5 at 180 "
       "degrees.")


@figure("a1-variance-direction", size=(FULL, 2.4), panels=2, ratios=(1, 1.3), alt=ALT)
def var_dir(a, b):
    a.view(-3.8, 3.9, -3.8, 3.9)
    a.axes(-3.4, 3.4, -3.4, 3.4, xlabel="", ylabel="", xticks=[-3, 3], yticks=[-3, 3], over=0.3)
    a.curve(PEANUT, color="accent")
    for p in XC:
        a.point(p, color="ink", r=1.4)
    a.caption = r"$\pm(\mathbf{w}^{\mathsf T}S\mathbf{w}/3)\,\mathbf{w}$"
    b.aspect = "auto"
    b.axes(0, 180, 0, 9.5, xlabel=r"\theta", ylabel="", xticks=[0, 45, 90, 135, 180],
           xticklabels=["", r"45^\circ", r"90^\circ", r"135^\circ", r"180^\circ"], yticks=[1, 5, 9], grid=True,
           over=0.6)
    b.path([(math.degrees(t), v) for t, v in zip(T, V)], color="accent", width=style.CURVE)
    b.point((45, 9), color="accent", r=1.5)
    b.point((135, 1), color="accent", r=1.5)
    b.caption = r"$\mathbf{w}^{\mathsf T}S\mathbf{w} = 5 + 4\sin 2\theta$"
