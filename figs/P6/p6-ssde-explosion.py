"""P6, Chapter 5, fig:ssde-explosion. A drift x^2 explodes, and a drift -x^3 brings the paths back.

(a) Five paths of the scheme of Euler and Maruyama for dX = X^2 dt + 0.5 dB from 1 with the step 10^-4, each run until
it leaves [-5, 20], and the solution 1/(1 - t) of x' = x^2, drawn up to 20. (b) Five paths of the scheme for
dX = -X^3 dt + dB from 3 on [0, 10] with the step 10^-3. Both use numpy's default generator with the seed 58. The
program checks that every path of (a) leaves through the top between the times 0.75 and 0.95, and that every path of (b) is in
[-2, 2] from the time 0.5 on and never above 3.2.
"""

import math

import numpy as np
from mhb.figlib import FULL, figure

from _itof import curve, thin

RNG = np.random.default_rng(58)
HA = 1e-4
UP = []
for _ in range(5):
    z = math.sqrt(HA) * RNG.standard_normal(30000)
    x, path = 1.0, [1.0]
    for w in z.tolist():
        x = x + x * x * HA + 0.5 * w
        path.append(x)
        if not -5 <= x <= 20:
            break
    UP.append(np.array(path))
assert all(p[-1] > 20 and -5 <= p[:-1].min() for p in UP)
EXIT = [len(p) * HA for p in UP]
assert 0.75 < min(EXIT) and max(EXIT) < 0.95

HB, NB = 1e-3, 10000
TB = np.linspace(0, 10, NB + 1)
DOWN = np.empty((5, NB + 1))
DOWN[:, 0] = 3.0
ZB = math.sqrt(HB) * RNG.standard_normal((5, NB))
for k in range(NB):
    x = DOWN[:, k]
    DOWN[:, k + 1] = x - x ** 3 * HB + ZB[:, k]
assert np.all(np.abs(DOWN[:, 500:]) <= 2) and np.abs(DOWN[:, 1000:]).max() < 1.9 and DOWN.max() < 3.2 and DOWN.min() > -3

ALT = ("Two panels. The first one shows five ragged paths that start at 1, rise slowly near a dashed smooth "
       "curve, 1 over 1 minus t, and then shoot up past the top of the picture at 20, at times between about 0.75 "
       "and 0.95, a little before the dashed curve does. The second one shows five ragged paths that start at 3, drop within a "
       "fraction of a time unit and then wander between about -1.9 and 1.9 up to the time 10.")

COLORS = ("series1", "series2", "series3", "series4", "series5")


@figure("p6-ssde-explosion", size=(FULL, 2.2), panels=2, share=False, aspect="auto", alt=ALT)
def explosion(a, b):
    a.axes(0, 1.2, -2, 20, xlabel="t", ylabel="", xticks=[0.5, 1], yticks=[5, 10, 15, 20], over=0.05,
           origin=(0, -2), zero="")
    a.path([(0, 0), (1.2, 0)], color="muted", width=0.3)
    for p, color in zip(UP, COLORS):
        tp = np.arange(len(p)) * HA
        a.curve(thin(tp, np.minimum(p, 20.5), 200), color=color, width=0.45)
    a.path(curve(lambda t: 1 / (1 - t), 0, 0.95, 300), color="ink", width=0.8, dash="dashed")
    b.axes(0, 10, -3, 3.3, xlabel="t", ylabel="", xticks=[2, 4, 6, 8, 10], yticks=[-2, 0, 2], over=0.3,
           origin=(0, -3), zero="")
    b.path([(0, 0), (10, 0)], color="muted", width=0.3)
    for p, color in zip(DOWN, COLORS):
        b.curve(thin(TB, p, 250), color=color, width=0.45)
