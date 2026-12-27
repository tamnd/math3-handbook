"""P7, Chapter 12, fig:cvlm-convolution. The densities of N(0, 1), of N(0, pi/2 - 1) and of their convolution N(0, pi/2).
The program checks the convolution with a sum over a grid.
"""

import math

from mhb.figlib import WIDE, figure


def dens(x, v):
    return math.exp(-x * x / (2 * v)) / math.sqrt(2 * math.pi * v)


V = math.pi / 2 - 1
assert abs(V - 0.571) < 5e-4
for x in (0, 0.7, 2):
    total = 0.01 * sum(dens(0.01 * k, 1) * dens(x - 0.01 * k, V) for k in range(-900, 901))
    assert abs(total - dens(x, math.pi / 2)) < 1e-9
XS = [-4 + 0.05 * k for k in range(161)]

ALT = ("Three bell curves around 0. The dotted curve is the highest, 0.53, and the narrowest. The solid curve has the height 0.40. The "
       "thick colored curve is the lowest, 0.32, and the widest.")


@figure("p7-cvlm-convolution", size=(WIDE, 2.2), aspect="auto", alt=ALT)
def convolution(c):
    c.axes(-4, 4, 0, 0.56, xlabel="x", ylabel="", xticks=[-3, -2, -1, 0, 1, 2, 3], yticks=[0.2, 0.4], origin=(-4, 0), over=0.0, zero="")
    c.curve([(x, dens(x, V)) for x in XS], color="ink", width=0.9, dash="dotted")
    c.curve([(x, dens(x, 1)) for x in XS], color="ink", width=0.9)
    c.curve([(x, dens(x, math.pi / 2)) for x in XS], width=1.8)
