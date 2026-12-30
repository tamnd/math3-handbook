"""F11, Chapter 10, fig:freu-sigma. The loop sigma(x) in the suspension of X.

The suspension is drawn as a spindle: the north pole N at the top, the south pole S at the bottom, and the type X as
an ellipse at the middle height. A meridian through the point of the ellipse at the angle th is the curve
t -> (RX cos th sin(pi t), YN (1 - t) + RY sin th sin(pi t)), which starts at N, meets the ellipse at t = 1/2 and ends
at S. The meridian m_x of a point x goes from N to S, and the meridian m_{x_0} of the base point is drawn in the
other direction, so that the two together form the loop sigma(x) = m_x . m_{x_0}^{-1} at N.

The program checks that each meridian starts at N, passes through its point of the ellipse and ends at S.
"""

import math

import numpy as np

from mhb.figlib import figure

W, H = 3.6, 2.5
CX, YN, YS = 1.8, 2.25, 0.25          # the axis, and the heights of N and S
YM = (YN + YS) / 2
RX, RY = 1.15, 0.2
TH_X, TH_0 = math.radians(-50), math.radians(-130)      # the angles of x and of x_0 on the ellipse


def meridian(th, m=81):
    t = np.linspace(0, 1, m)
    x = CX + RX * math.cos(th) * np.sin(math.pi * t)
    y = YN + (YS - YN) * t + RY * math.sin(th) * np.sin(math.pi * t)
    return np.stack([x, y], axis=1)


def on_ellipse(th):
    return np.array([CX + RX * math.cos(th), YM + RY * math.sin(th)])


for th in (0.0, math.pi, TH_X, TH_0):
    p = meridian(th)
    assert np.allclose(p[0], (CX, YN)) and np.allclose(p[-1], (CX, YS)) and np.allclose(p[40], on_ellipse(th))

ALT = ("A spindle with the north pole N at the top and the south pole S at the bottom, and an ellipse X around its "
       "middle with two points x and x_0. The meridian m_x through x runs from N down to S with an arrow; the "
       "meridian through x_0 runs back from S up to N with an arrow, labeled m_{x_0}^{-1}. Together they form the "
       "loop sigma(x) at N.")


@figure("f11-freu-sigma", size=(W, H), alt=ALT)
def sigma(c):
    c.view(0, W, 0, H)
    for th in (0.0, math.pi):
        c.path(meridian(th), color="muted", width=0.6)
    a = np.linspace(0, 2 * math.pi, 145)
    ell = np.stack([CX + RX * np.cos(a), YM + RY * np.sin(a)], axis=1)
    c.path(ell[:73], color="muted", width=0.5, dash="dashed")          # the back half of X
    c.path(ell[72:], color="muted", width=0.5)                         # the front half of X
    mx = meridian(TH_X)
    c.path(mx[:41], color="accent", width=1.0, arrow="->")
    c.path(mx[40:], color="accent", width=1.0)
    m0 = meridian(TH_0)[::-1]
    c.path(m0[:41], color="ink", width=1.0, arrow="->")
    c.path(m0[40:], color="ink", width=1.0)
    c.point((CX, YN), r"\mathrm{N}", pos="above")
    c.point((CX, YS), r"\mathrm{S}", pos="below")
    c.point(on_ellipse(TH_X), "x", pos="below right")
    c.point(on_ellipse(TH_0), "x_0", pos="below left")
    c.label(mx[22], "m_x", pos="right", color="accent")
    c.label(m0[58], r"m_{x_0}^{-1}", pos="left", color="ink")
    c.label((CX + RX + 0.05, YM + 0.05), "X", pos="right", color="muted")
