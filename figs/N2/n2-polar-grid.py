"""N2, Chapter 5, fig:chain-polar-grid.

The polar map P(r, theta) = (r cos theta, r sin theta). (a) A grid of the rectangle [0.5, 2] x [0, pi/2] in the
(r, theta) plane, with one cell shaded. (b) Its image: rays and quarter circles, with the image of the shaded cell.

The method: the program computes the area of the image of the shaded cell [r0, r0 + dr] x [t0, t0 + dt] exactly,
((r0 + dr)^2 - r0^2) dt / 2, and checks that it is close to r dr dt at the middle radius, the factor det J_P = r.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure

R = np.linspace(0.5, 2.0, 7)
T = np.linspace(0, math.pi / 2, 7)
R0, DR = R[4], R[5] - R[4]
T0, DT = T[3], T[4] - T[3]
AREA = ((R0 + DR) ** 2 - R0 ** 2) * DT / 2
assert abs(AREA - (R0 + DR / 2) * DR * DT) < 1e-12
assert abs(AREA - R0 * DR * DT) < 0.2 * AREA
ALT = ("Two panels. On the left, a rectangle in the plane with axes r and theta, from r = 0.5 to 2 and theta = 0 "
       "to pi/2, divided by a grid into small equal rectangles, one of them shaded. On the right, the image in the "
       "x, y plane: straight rays from the origin and quarter circles, which cut a quarter ring into curved cells. "
       "The image of the shaded cell is a curved cell, larger than cells near the origin.")


def cell_image(n=12):
    a = np.linspace(T0, T0 + DT, n)
    return ([(R0 * math.cos(t), R0 * math.sin(t)) for t in a]
            + [((R0 + DR) * math.cos(t), (R0 + DR) * math.sin(t)) for t in a[::-1]])


@figure("n2-polar-grid", size=(FULL, 2.3), panels=2, alt=ALT)
def polar_grid(a, b):
    a.axes(0, 2.3, 0, 1.85, xlabel="r", ylabel=r"\theta", xticks=(0.5, 1, 1.5, 2), yticks=(math.pi / 2,),
           yticklabels=(r"\pi/2",))
    for r in R:
        a.segment((r, 0), (r, math.pi / 2), color="accent", width=0.6)
    for t in T:
        a.segment((R[0], t), (R[-1], t), color="accent", width=0.6)
    a.region([(R0, T0), (R0 + DR, T0), (R0 + DR, T0 + DT), (R0, T0 + DT)], k=0.45)
    a.caption = r"the $(r, \theta)$ plane"
    b.axes(0, 2.2, 0, 2.2, xticks=(1, 2), yticks=(1, 2))
    for r in R:
        b.arc((0, 0), r, 0, 90, color="accent", width=0.6)
    for t in T:
        b.segment((R[0] * math.cos(t), R[0] * math.sin(t)), (R[-1] * math.cos(t), R[-1] * math.sin(t)),
                  color="accent", width=0.6)
    b.region(cell_image(), k=0.45)
    b.caption = r"the image under $\mathbf{P}$"
