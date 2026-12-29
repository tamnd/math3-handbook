"""C17, Chapter 5, fig:mxmn-two-lines. Douglas-Rachford for two lines through 0.

L0 is the x1-axis and L the line through 0 at the angle theta = pi/6. With B = N_{L0} and A = N_L the
iteration z_{k+1} = z_k + P_L(2 P_{L0} z_k - z_k) - P_{L0} z_k is multiplication by cos(theta) e^{i theta}.
From z0 = (1, 1) it gives (0.3170, 1.1830), (-0.2745, 1.0245), (-0.6495, 0.6495), (-0.7684, 0.2059), as the
function DouglasRachford of examples/C17/splitting prints. The shadows are x_k = P_{L0} z_k = (z_k1, 0).
"""

import numpy as np

from mhb.figlib import FULL, figure

TH = np.pi / 6
U = np.array([np.cos(TH), np.sin(TH)])


def p0(z):
    return np.array([z[0], 0.0])


def pl(z):
    return float(np.dot(z, U)) * U


ZS = [np.array([1.0, 1.0])]
for _ in range(4):
    z = ZS[-1]
    x = p0(z)
    ZS.append(z + pl(2 * x - z) - x)
TABLE = [(1, 1), (0.3170, 1.1830), (-0.2745, 1.0245), (-0.6495, 0.6495), (-0.7684, 0.2059)]
assert all(np.allclose(ZS[k], TABLE[k], atol=1e-4) for k in range(5))
w = complex(1, 1)
for k in range(5):
    assert abs(complex(*ZS[k]) - w) < 1e-12
    w *= np.cos(TH) * np.exp(1j * TH)
XS = [p0(z) for z in ZS]

ALT = ("The horizontal axis L_0 and a line L through the origin at 30 degrees. Five dots z_0 to z_4 start at "
       "(1, 1) and turn counterclockwise around the origin while they move closer to it. A dashed vertical line "
       "joins each z_k to its shadow x_k on the axis, drawn as a hollow dot.")


@figure("c17-mxmn-two-lines", size=(FULL, 2.4), alt=ALT)
def two_lines(c):
    c.view(-1.2, 1.75, -0.45, 1.45)
    c.segment((-1.2, 0), (1.6, 0), color="ink", width=0.8)
    c.segment(tuple(-0.7 * U), tuple(1.75 * U), color="muted", width=0.8)
    c.label((1.6, 0), "L_0", pos="above", gap=3)
    c.label(tuple(1.75 * U), r"L_{\pi/6}", pos="above", color="muted", gap=3)
    c.path([tuple(z) for z in ZS], color="accent", width=0.8, dash="dotted")
    for z, x in zip(ZS, XS):
        c.helper(tuple(z), tuple(x))
        c.point(tuple(x), r=1.4, hollow=True)
        c.point(tuple(z), r=1.6, color="accent")
    pos = ("right", "above right", "above left", "left", "left", "below left", "below")
    for k, z in enumerate(ZS):
        c.label(tuple(z), f"z_{k}", pos=pos[k], color="accent", gap=3)
    c.label(tuple(XS[0]), "x_0", pos="below", gap=3)
    c.label(tuple(XS[1]), "x_1", pos="below", gap=3)
    c.label(tuple(XS[2]), "x_2", pos="below", gap=3)
