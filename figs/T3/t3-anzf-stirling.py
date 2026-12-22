"""T3, Chapter 2, fig:anzf-stirling. A sector for Stirling's formula and the size of its error on three rays.

The right panel has |z| |R(z)| for |z| from 0.4 to 6 on the rays with argument 0, pi/2 and 5 pi/6, where R is the
difference of log Gamma and the main term. The program checks that the three values are near 1/12 at |z| = 6, and that
the largest value on the third ray is 0.177."""

import math

import numpy as np

from mhb.figlib import FULL, figure

from _anzf import log_gamma, main_term

RAYS = ((0.0, "series1", "solid"), (math.pi / 2, "series2", "dashed"), (5 * math.pi / 6, "series3", "dotted"))


def size(r, a):
    z = r * np.exp(1j * a)
    return np.abs(z) * np.abs(log_gamma(z) - main_term(z))


R = np.linspace(0.4, 6, 701)
for a, _, _ in RAYS:
    assert abs(size(R, a)[-1] - 1 / 12) < 3e-4
assert abs(size(R, RAYS[2][0]).max() - 0.177) < 5e-4

ALT = ("Left: the plane with a shaded sector that leaves out a narrow wedge around the negative real axis, and three rays "
       "from 0 in it, to the right, straight up, and to the upper left. Right: three curves for |z| from 0.4 to 6. The "
       "solid one is flat, the dashed one falls a little, and the dotted one starts at twice the height and swings. All "
       "three approach a thin horizontal line at one twelfth.")


@figure("t3-anzf-stirling", size=(FULL, 1.95), panels=2, share=False, ratios=(1, 1.5), alt=ALT)
def stirling(a, b):
    d = math.pi / 6
    a.view(-1.35, 1.45, -1.2, 1.25)
    arc = [(1.05 * math.cos(u), 1.05 * math.sin(u)) for u in np.linspace(-math.pi + d, math.pi - d, 91)]
    a.region([(0, 0)] + arc, color="series1")
    a.arrow((-1.3, 0), (1.35, 0), width=0.5)
    a.arrow((0, -1.15), (0, 1.2), width=0.5)
    for u, color, dash in RAYS:
        a.segment((0, 0), (1.05 * math.cos(u), 1.05 * math.sin(u)), color=color, width=1.3, dash=dash)
    a.arc((0, 0), 0.62, math.pi - d, math.pi, color="ink", width=0.5)
    a.label((-0.8, 0.2), r"\delta", pos="center", size="small")
    a.caption = "the sector"
    b.aspect = "auto"
    b.axes(0, 6, 0, 0.18, xlabel="|z|", ylabel="", xticks=[1, 2, 3, 4, 5, 6], yticks=[1 / 12],
           yticklabels=[r"\frac{1}{12}"], over=0.25, zero="0", bare=())
    b.construction((0, 1 / 12), (6, 1 / 12))
    for u, color, dash in RAYS:
        b.curve(list(zip(R, size(R, u))), color=color, width=1.1, dash=dash)
    b.caption = r"$|z| \cdot |R(z)|$ on the rays"
