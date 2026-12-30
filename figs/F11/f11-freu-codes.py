"""F11, Chapter 10, fig:freu-codes. The codes over the two poles of the suspension.

At the bottom, the poles N and S. A loop u at N is a circle through N on its left side. The meridian m_{x_1} is an
arc from N to S above the line of the poles, and a path q from N to S is a dashed arc below it. At the top, the
type of codes over each pole, with the equivalence E_{x_1, u} between them; under each name, the data of a code.

The program checks that the loop passes through N, that both arcs start at N and end at S, and that the arcs stay
away from the short dashed lines that join each pole to its type of codes.
"""

import math

import numpy as np

from mhb.figlib import figure

W, H = 4.7, 2.35
NP, SP = np.array([1.05, 0.62]), np.array([3.85, 0.62])       # the poles
LR = 0.36                                                   # the radius of the loop u
LC = NP - (LR, 0)                                           # its center
TOP, SUB = 2.05, 1.66                                       # the heights of the names and of the data


def arc(h, m=81):
    t = np.linspace(0, 1, m)[:, None]
    return NP + t * (SP - NP) + h * np.sin(math.pi * t) * np.array([0.0, 1.0])


UP, DOWN = arc(0.5), arc(-0.42)
assert np.isclose(np.linalg.norm(NP - LC), LR)
for a in (UP, DOWN):
    assert np.allclose(a[0], NP) and np.allclose(a[-1], SP)
    assert np.all(np.abs(a[1:-1, 0] - NP[0]) > 0) and np.all(np.abs(a[1:-1, 0] - SP[0]) > 0)

ALT = ("At the bottom the poles N and S. A loop u at N, the meridian m_{x_1} as an arc from N to S above, and a "
       "dashed path q from N to S below. At the top, Code_N(u) over N and Code_S(u . m_{x_1}) over S, with an arrow "
       "E_{x_1,u} between them. Under them the data of a code: a point x_2 with sigma(x_2) = u, and a point x with "
       "m_x = u . m_{x_1}.")


@figure("f11-freu-codes", size=(W, H), alt=ALT)
def codes(c):
    c.view(0, W, 0, H)
    c.circle(LC, LR, color="ink", width=0.8)
    c.path(UP, color="accent", width=1.0, arrow="->")
    c.path(DOWN, color="muted", width=0.8, dash="dashed", arrow="->")
    c.point(NP)
    c.label(NP + (0.1, -0.2), r"\mathrm{N}", pos="center")          # between the loop and the dashed path
    c.point(SP, r"\mathrm{S}", pos="below right")
    c.label(LC - (LR, 0), "u", pos="left")
    c.label(UP[40], r"m_{x_1}", pos="above", color="accent")
    c.label(DOWN[40], "q", pos="below", color="muted")
    c.label((NP[0], TOP), r"\mathrm{Code}_{\mathrm{N}}(u)", pos="center")
    c.label((SP[0], TOP), r"\mathrm{Code}_{\mathrm{S}}(u \bullet m_{x_1})", pos="center")
    c.arrow((NP[0] + 0.62, TOP), (SP[0] - 0.95, TOP), width=0.8)
    c.label(((NP[0] + SP[0]) / 2 - 0.16, TOP), r"E_{x_1, u}", pos="above", size="footnotesize")
    c.label((NP[0], SUB), r"x_2,\ \sigma(x_2) = u", pos="center", size="footnotesize")
    c.label((SP[0], SUB), r"x,\ m_x = u \bullet m_{x_1}", pos="center", size="footnotesize")
    for p in (NP, SP):
        c.path([(p[0], SUB - 0.17), (p[0], p[1] + 0.2)], color="muted", width=0.4, dash="dashed")
