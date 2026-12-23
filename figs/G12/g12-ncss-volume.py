"""G12, Chapter 11, fig:ncss-volume.

The volume 4 pi sinh^2 r of the ball B_r in SL(2, R) on a logarithmic scale, with pi e^(2r) and (4/3) pi r^3.

The program checks the volume by a sum over the hyperbolic disk of radius 2r and the values of the text.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure


def vol(r):
    return 4 * math.pi * math.sinh(r) ** 2


for r, want in ((1, 17.36), (2, 165.30), (3, 1261.13)):
    assert abs(vol(r) - want) < 0.005
    n = 20000
    s = (np.arange(n) + 0.5) * 2 * r / n
    assert abs(2 * math.pi * float(np.sinh(s).sum()) * 2 * r / n - vol(r)) < 1e-4 * vol(r)
assert abs(vol(3) / (math.pi * math.exp(6)) - 1) < 0.006
X, Y, END = 2.0, 0.95, 3.6
ALT = ("Three rising curves over r from 0 to 3.6 with a logarithmic scale. The solid curve comes from below and joins the "
       "dashed straight line. The dotted curve bends away below them.")


@figure("g12-ncss-volume", size=(0.72 * FULL, 2.5), alt=ALT)
def picture(c):
    def curve(f):
        rs = [r for r in np.linspace(0, END, 361) if f(r) >= 0.1]
        return [(X * r, Y * (math.log10(f(r)) + 1)) for r in rs]

    ds = range(5)
    for e in ds:
        c.path([(0, Y * e), (X * END, Y * e)], color="light", width=0.5, layer=0)
    c.axes(0, X * END, 0, Y * 4.3, xlabel="r", ylabel="", xticks=[X * j for j in range(4)], xticklabels=["0", "1", "2", "3"],
           yticks=[Y * e for e in ds], yticklabels=["0.1", "1", "10", "100", "1000"], over=0.3)
    c.path(curve(lambda r: math.pi * math.exp(2 * r)), color="ink", width=0.9, dash="dashed")
    c.path(curve(lambda r: 4 / 3 * math.pi * r ** 3), color="ink", width=0.9, dash="dotted")
    c.path(curve(vol), color="accent", width=1.4)
