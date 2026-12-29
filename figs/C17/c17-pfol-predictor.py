"""C17, Chapter 12, fig:pfol-predictor. Predictor and corrector steps on the program of the volume.

From x(1) a predictor step moves along the tangent x'(t) = -phi''(x)^{-1} c of the path, to the point
x + (t' - t) x'(t) with the largest t' for which lambda_{t'} stays at most 1/2 (found by bisection). Then full
Newton steps for f_{t'} (correctors) bring the decrement below 1/9. The program checks that each predictor step
multiplies t by more than 1.5, that two correctors suffice each time, and draws three rounds.
"""

import numpy as np

from _pfol import BETA, centre, lam, newton, tangent
from mhb.figlib import figure


def predictor(t, x, r=0.5):
    v = tangent(t, x)
    lo, hi = 1.0, 2.0
    while lam(t * hi, x + (t * hi - t) * v) <= r:
        lo, hi = hi, 2 * hi
    for _ in range(60):
        mid = (lo + hi) / 2
        if lam(t * mid, x + (t * mid - t) * v) <= r:
            lo = mid
        else:
            hi = mid
    return t * lo, x + (t * lo - t) * v


ROUNDS = []                 # (t, x, t', predicted point, corrector points)
t, x = 1.0, centre(1.0)
for _ in range(3):
    t2, y = predictor(t, x)
    assert t2 > 1.5 * t
    cor = []
    while lam(t2, y if not cor else cor[-1]) > BETA:
        z = y if not cor else cor[-1]
        cor.append(z + newton(t2, z)[0])
    assert len(cor) == 2
    ROUNDS.append((t, x, t2, y, cor))
    t, x = t2, cor[-1]
PATH = [tuple(centre(s)) for s in np.geomspace(0.9, 5.0, 80)]

ALT = ("The same part of the plane as in the figure of short steps, with the central path as a thick curve. Three "
       "long arrows leave the path along its tangent and end a little below it, since the path bends upward. "
       "From the end of each "
       "long arrow two short arrows lead back to the path: the corrector steps.")


@figure("c17-pfol-predictor", size=(3.4, 2.2), alt=ALT)
def predictor_fig(a):
    a.view(2.15, 3.08, 0.6, 0.98)
    a.axes(2.2, 3.0, 0.62, 0.95, xlabel="x_1", ylabel="x_2", xticks=(2.4, 2.6, 2.8, 3.0), yticks=(0.7, 0.8, 0.9),
           origin=(2.2, 0.62), zero="", over=0.04)
    a.path(PATH, color="ink", width=1.0)
    for t, x, t2, y, cor in ROUNDS:
        a.arrow(tuple(x), tuple(y), color="accent", width=1.0)
        prev = y
        for z in cor:
            a.arrow(tuple(prev), tuple(z), color="ink", width=0.5)
            prev = z
        a.point(tuple(x), r=1.3)
        a.label(tuple(x), f"t = {t:.2f}", pos="above left", gap=5, size="small", halo=True)
