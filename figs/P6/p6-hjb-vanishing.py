"""P6, Chapter 10, fig:hjb-vanishing. The vanishing viscosity limit for the data |y|.

v_eps(x) = -1/2 - eps log[e^{-x/eps} Phi((x - 1)/sqrt eps) + e^{x/eps} Phi(-(x + 1)/sqrt eps)] at the time to go 1
(ex:hjb-vanishing), for eps = 1 (dotted), 0.1 (dashed), 0.01 (dash-dot), and the Hopf-Lax solution x^2/2 for
|x| <= 1 and |x| - 1/2 beyond (solid), on [-2, 2]. The program checks v_eps(0) = 0.6479, 0.1460, 0.0254, that each
v_eps lies above the Hopf-Lax solution, and that the curves decrease with eps.
"""

import numpy as np
from mhb.figlib import FULL, figure

from _hjb import curve, hopf_lax, v_eps

EPS = (1.0, 0.1, 0.01)
XS = np.linspace(-2, 2, 401)
for e, want in zip(EPS, (0.6479, 0.1460, 0.0254)):
    assert abs(v_eps(0, e) - want) < 5e-5
    assert min(v_eps(x, e) - hopf_lax(x) for x in XS) > -1e-12
assert all(v_eps(x, 1.0) >= v_eps(x, 0.1) - 1e-12 >= v_eps(x, 0.01) - 2e-12 for x in XS)
assert abs(v_eps(2, 1.0) - 1.5888) < 1e-4

ALT = ("Four curves over x from -2 to 2, symmetric about 0. The solid curve is a parabola from 0 at 0 up to 0.5 at "
       "-1 and 1, continued by straight lines up to 1.5 at -2 and 2. The dash-dot curve lies just above it. The "
       "dashed curve lies a little higher, at about 0.15 at 0. The dotted curve is highest, at about 0.65 at 0 and "
       "about 1.59 at the ends.")


@figure("p6-hjb-vanishing", size=(FULL * 0.75, 2.1), aspect="auto", alt=ALT)
def vanishing(c):
    c.axes(-2, 2, 0, 1.7, xlabel="x", ylabel="", xticks=[-2, -1, 1, 2], yticks=[0.5, 1, 1.5], over=0.08,
           origin=(0, 0), zero="0")
    c.curve(curve(hopf_lax, -2, 2), color="ink", width=1.0)
    for e, dash, color in zip(EPS, ("dotted", "dashed", "dash dot"), ("series1", "series2", "series3")):
        c.curve(curve(lambda x: v_eps(x, e), -2, 2), color=color, width=0.8, dash=dash)
