"""P1, Chapter 13, fig:box-muller. The Box-Muller transform (u1, u2) -> (R cos T, R sin T) with R = sqrt(-2 ln u1)
and T = 2 pi u2.

Panel (a): 1000 uniform points in the unit square, from numpy's default generator with the seed 13, and three
vertical lines u1 = 0.05, 0.3, 0.8 and four horizontal lines u2 = 0.125, 0.375, 0.625, 0.875. Panel (b): the images of the
points, which are independent standard normal pairs. A vertical line goes to the circle of the radius sqrt(-2 ln u1),
2.45, 1.55 and 0.67; a horizontal line goes to a ray at the angle 2 pi u2, here the four diagonal directions. Small u1 gives the far points. The program
checks that the sample means of the two coordinates are within 0.1 of 0, that their variances are within 0.1 of 1,
and that 1 - e^{-1/2} = 39.3 percent of the pairs is near the fraction in the unit disc (within 4 points).
"""

import math

import numpy as np

from mhb.figlib import FULL, figure, style

RNG = np.random.default_rng(13)
U = RNG.random((1000, 2))
R = np.sqrt(-2 * np.log(U[:, 0]))
Z = np.stack([R * np.cos(2 * np.pi * U[:, 1]), R * np.sin(2 * np.pi * U[:, 1])], axis=1)
assert (abs(Z.mean(axis=0)) < 0.1).all() and (abs(Z.var(axis=0) - 1) < 0.1).all()
assert abs((R < 1).mean() - (1 - math.exp(-0.5))) < 0.04
U1 = [0.05, 0.3, 0.8]
U2 = [0.125, 0.375, 0.625, 0.875]
assert [round(math.sqrt(-2 * math.log(u)), 2) for u in U1] == [2.45, 1.55, 0.67]

ALT = ("Two panels. (a) A square with 1000 scattered dots, three vertical lines and four horizontal lines. (b) A "
       "round cloud of 1000 dots, dense at the centre and thin at the edge, with three circles and four rays from "
       "the centre, the images of the lines of panel (a).")


@figure("p1-box-muller", size=(FULL, 2.5), panels=2, share=False, aspect="equal", alt=ALT)
def box_muller(a, b):
    a.axes(0, 1.05, 0, 1.05, xlabel="u_1", ylabel="u_2", xticks=[0.5, 1], yticks=[0.5, 1], origin=(0, 0),
           over=0.0, halo=True)
    for u, v in U:
        a.point((u, v), color="muted", r=0.6)
    for u in U1:
        a.segment((u, 0), (u, 1), color="accent", width=style.VECTOR)
    for v in U2:
        a.segment((0, v), (1, v), color="ink", width=style.CTRL, dash="dashed")
    a.caption = "uniform pairs"
    b.axes(-3.4, 3.4, -3.4, 3.4, xlabel="z_1", ylabel="z_2", xticks=[-2, 2], yticks=[-2, 2], zero="", over=0.0, halo=True)
    for x, y in Z:
        if max(abs(x), abs(y)) < 3.4:
            b.point((x, y), color="muted", r=0.6)
    for u in U1:
        b.circle((0, 0), math.sqrt(-2 * math.log(u)), color="accent", width=style.VECTOR)
    for v in U2:
        t = 2 * math.pi * v
        b.segment((0, 0), (3.3 * math.cos(t), 3.3 * math.sin(t)), color="ink", width=style.CTRL, dash="dashed")
    b.caption = "normal pairs"
