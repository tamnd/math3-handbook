"""C8, Chapter 11, fig:kam-averaging. x' = -eps x (1 + 2 cos t) and its average, from the closed formulas.

The program asserts |x - e^(-eps t)| < 3 eps for eps = 0.1 and 0.02 on 0 <= t <= 3/eps.
"""

import numpy as np

from mhb.figlib import FULL, figure, style


def x(e, t):
    return np.exp(-e * (t + 2 * np.sin(t)))


GAP = {}
for e in (0.1, 0.02):
    t = np.linspace(0, 3 / e, 6001)
    d = (x(e, t) - np.exp(-e * t)) / e
    assert np.abs(d).max() < 3
    GAP[e] = list(zip(e * t, d))
T = np.linspace(0, 30, 601)

ALT = ("Two panels. Left: over the time t from 0 to 30 an accent curve with ripples falls and winds around a dashed "
       "smooth curve. Right: the difference divided by epsilon, over epsilon t from 0 to 3: a slow wave in ink and a "
       "fast light wave, both between -2.3 and 2.3 and both decaying.")


@figure("c8-kam-averaging", size=(FULL, 2.3), panels=2, aspect="auto", alt=ALT)
def averaging(a, b):
    a.axes(0, 31, 0, 1, xlabel="t", ylabel="x", xticks=(10, 20, 30), yticks=(0.5, 1), yticklabels=("0.5", "1"), zero="0")
    a.path(list(zip(T, x(0.1, T))), color="accent", width=style.CURVE)
    a.path(list(zip(T, np.exp(-0.1 * T))), color="ink", width=style.CURVE, dash="dashed")
    b.axes(0, 3.1, -3, 3, xlabel=r"\varepsilon t", ylabel="", xticks=(1, 2, 3), yticks=(-3, 0, 3), yticklabels=("-3", "0", "3"),
           origin=(0, -3))
    b.path(GAP[0.02][::6], color="light", width=0.8 * style.CURVE)
    b.path(GAP[0.1][::20], color="ink", width=style.CURVE)
