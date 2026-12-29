"""C17, Chapter 12, fig:pfol-tube. Short steps along the central path of the program of the volume.

From x_0 = x(1) the program makes the short steps of thm:pfol-short-step: t grows by the factor
1 + (5/36)/(1/9 + sqrt 5), then one full Newton step for f_t. It checks that the decrement is at most 1/4 before
and at most 1/9 after each Newton step. It draws the sets {lambda_t <= 1/9} for four of the values t_k, the path
for 0.9 <= t <= 4, and the points x_k.
"""

import numpy as np

from _pfol import BETA, GAMMA, NU, centre, level, newton
from mhb.figlib import figure

GROWTH = 1 + GAMMA / (BETA + np.sqrt(NU))
T, X = [1.0], [centre(1.0)]
while T[-1] < 3.0:
    t = T[-1] * GROWTH
    d, before = newton(t, X[-1])
    x = X[-1] + d
    after = newton(t, x)[1]
    assert before <= 0.25 and after <= BETA
    T.append(t)
    X.append(x)
assert len(T) == 21 and 3 < T[-1] < 3.2           # 20 steps from t = 1 to t > 3
SHOW = [0, 6, 12, 19]
SETS = [level(T[k], BETA, centre(T[k], X[k])) for k in SHOW]
PATH = [tuple(centre(t)) for t in np.geomspace(0.9, 4.0, 80)]

ALT = ("A part of the plane with x_1 from 2.2 to 3 and x_2 from 0.62 to 0.95. A thick curve, the central path, rises from "
       "the left to the upper right. Four small closed curves surround points of the path: the sets where the "
       "decrement is at most 1/9, for four values of t between 1 and 3. Twenty-one dots lie on the "
       "path or very close to it: the points of the short steps.")


@figure("c17-pfol-tube", size=(3.4, 2.2), alt=ALT)
def tube(a):
    a.view(2.15, 3.08, 0.6, 0.98)
    a.axes(2.2, 3.0, 0.62, 0.95, xlabel="x_1", ylabel="x_2", xticks=(2.4, 2.6, 2.8, 3.0), yticks=(0.7, 0.8, 0.9),
           origin=(2.2, 0.62), zero="", over=0.04)
    for pts in SETS:
        a.region(pts, color="accent")
        a.path(pts, color="accent", width=0.6, closed=True)
    a.path(PATH, color="ink", width=1.0)
    for x in X:
        a.point(tuple(x), r=1.1)
    for k, pos in zip(SHOW, ["above", "above", "above", "below right"]):
        a.label(tuple(X[k]), f"t = {T[k]:.2f}", pos=pos, gap=13 if pos == "above" else 6, size="small", halo=True)
