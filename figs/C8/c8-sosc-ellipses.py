"""C8, Chapter 4, fig:sosc-ellipses. The kinetic and the potential ellipse of the double pendulum.

(a) q . T_0 q = 1 and q . U_0 q = 1 in the angles. Along the shapes s_1 and s_2 the tangents of the two ellipses are
parallel; short pieces of them are drawn at one side. (b) In the normal coordinates the first is the unit circle and the second has
the half axes 1/nu_1 = 1.306563 and 1/nu_2 = 0.541196. Both facts are asserted.
"""

import math

import numpy as np
from sosckit import DOUBLE, modes

from mhb.figlib import figure, style

T, U = (np.array(m, float) for m in DOUBLE)
LAM, S = modes(T, U)
NU = np.sqrt(LAM)
assert np.max(np.abs(1 / NU - [1.306563, 0.541196])) < 5e-7


def ellipse(M):
    P = []
    for s in np.linspace(0, 2 * math.pi, 241):
        d = np.array([math.cos(s), math.sin(s)])
        P.append(tuple(d / math.sqrt(d @ M @ d)))
    return P


def tangent(M, p):
    g = M @ p
    d = np.array([-g[1], g[0]])
    return d / np.hypot(*d)


ALT = ("Two panels. In the first, a tilted ellipse and an upright ellipse with a common center; two dashed lines "
       "through the center meet both of them at points where short tangent pieces are parallel. In the second, a "
       "circle and an ellipse whose axes lie along the coordinate axes; the ellipse is wider and lower than the circle.")


@figure("c8-sosc-ellipses", size=(5.2, 2.6), panels=2, alt=ALT)
def ellipses(a, b):
    a.view(-1.75, 1.85, -1.75, 2.0)
    a.axes(-1.55, 1.55, -1.65, 1.7, xlabel=r"\theta_1", ylabel=r"\theta_2", xticks=(), yticks=(), zero="", over=0.1)
    a.curve(ellipse(T), color="series1", closed=True)
    a.curve(ellipse(U), color="series2", closed=True)
    for k in (0, 1):
        s = S[k] / np.hypot(*S[k])
        if s[1] < 0:
            s = -s
        r = 1.45 if k == 0 else 1.95
        a.segment(tuple(-r * s), tuple(r * s), color="ink", width=style.CTRL, dash="dashed")
        a.label(tuple(r * s), f"s_{k + 1}", pos="right" if k == 0 else "left", gap=2)
        dirs = []
        for M in (T, U):
            p = s / math.sqrt(s @ M @ s)
            assert np.hypot(*p) < r
            d = tangent(M, p)
            dirs.append(d)
            a.segment(tuple(p - 0.42 * d), tuple(p + 0.42 * d), color="ink", width=style.VECTOR)
            a.point(tuple(p), r=1.7)
        assert abs(dirs[0][0] * dirs[1][1] - dirs[0][1] * dirs[1][0]) < 1e-12
    b.view(-1.75, 1.85, -1.75, 2.0)
    b.axes(-1.55, 1.55, -1.65, 1.7, xlabel="y_1", ylabel="y_2", xticks=(), yticks=(), zero="", over=0.1)
    b.circle((0, 0), 1, color="series1", width=style.CURVE)
    b.curve([(math.cos(s) / NU[0], math.sin(s) / NU[1]) for s in np.linspace(0, 2 * math.pi, 241)], color="series2",
            closed=True)
    b.label((math.cos(2.2), math.sin(2.2)), "T_2", pos="above left", gap=2, color="series1")
    b.label((math.cos(-0.6) / NU[0], math.sin(-0.6) / NU[1]), "U_2", pos="below right", gap=2, color="series2")
