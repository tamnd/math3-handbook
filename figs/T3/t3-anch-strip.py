"""T3, Chapter 4, fig:anch-strip. The zeros of L(s, chi_-4) with sigma > -8 and |t| <= 30.

The program finds ten changes of sign of Z(t, chi_-4) for 0 < t < 30, compares them with the ten zeros that the Go
package prints, and checks that L is 0 at -1, -3, -5 and -7."""

import numpy as np

from _anch import MOD4, lvalue, zeros
from mhb.figlib import BACK, FULL, figure, tint

G = zeros(0, 30, MOD4)
WANT = [6.020949, 10.243770, 12.988098, 16.342607, 18.291993, 21.450611, 23.278377, 25.728756, 28.359634, 29.656384]
assert len(G) == 10 and np.abs(G - WANT).max() < 6e-7
TRIVIAL = (-1, -3, -5, -7)
assert np.abs(lvalue(TRIVIAL, MOD4, N=0)).max() < 1e-9 and abs(lvalue([-2], MOD4, N=0)[0] + 0.5) < 1e-9
ALT = ("A plane with t from -30 to 30 to the right and sigma from -8 to 2 upwards. The strip from sigma = 0 to 1 is "
       "shaded. Twenty dots lie on its dashed middle line, symmetric about t = 0, the nearest at t = 6.0 and -6.0. Four "
       "circles lie on the axis t = 0 below the strip, at sigma = -1, -3, -5 and -7.")


@figure("t3-anch-strip", size=(FULL, 2.0), aspect="auto", alt=ALT)
def strip(c):
    c.polygon([(-30, 0), (30, 0), (30, 1), (-30, 1)], fill=tint("accent", 0.8), color=None, layer=BACK)
    c.axes(-30, 32.5, -8, 2, xlabel="t", ylabel=r"\sigma", xticks=[-30, -20, -10, 10, 20, 30],
           yticks=[-7, -5, -3, -1, 1], over=0.6, zero="")
    c.segment((-30, 0.5), (30, 0.5), color="ink", width=0.6, dash="dashed")
    for g in G:
        for s in (-1, 1):
            c.point((s * g, 0.5), color="accent", r=1.8)
    for x in TRIVIAL:
        c.point((0, x), color="ink", hollow=True, r=2.0)
