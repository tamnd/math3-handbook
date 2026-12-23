"""N20, Chapter 3, fig:arco-pieces. Polar coordinates on 24 pieces of a rectangle and the linear images.

f(r, t) = (r cos t, r sin t). At the center (r0, t0) of a piece Df has the columns (cos t0, sin t0) and r0 (-sin t0, cos t0),
so the image of the piece under the linear map is a rectangle of the area r0 dr dt. The piece of the ring has the area
((r0 + dr/2)^2 - (r0 - dr/2)^2) dt / 2, which is the same number.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure

NR, NT = 4, 6
DR, DT = 1 / NR, math.pi / 2 / NT
CELLS = [(1 + (i + 0.5) * DR, (j + 0.5) * DT) for i in range(NR) for j in range(NT)]


def f(r, t):
    return np.array([r * math.cos(t), r * math.sin(t)])


def linear(c, r, t):
    """The value of the affine map with the derivative of f at c."""
    r0, t0 = c
    return f(r0, t0) + (r - r0) * np.array([math.cos(t0), math.sin(t0)]) + (t - t0) * r0 * np.array([-math.sin(t0), math.cos(t0)])


def around(c):
    r, t = c
    return [(r + a * DR / 2, t + b * DT / 2) for a, b in ((-1, -1), (1, -1), (1, 1), (-1, 1))]


def shoelace(p):
    return sum(p[i - 1][0] * p[i][1] - p[i - 1][1] * p[i][0] for i in range(len(p))) / 2


assert len(CELLS) == 24
for c in CELLS:
    ring = ((c[0] + DR / 2) ** 2 - (c[0] - DR / 2) ** 2) * DT / 2
    assert math.isclose(shoelace([linear(c, *p) for p in around(c)]), ring)
assert math.isclose(sum(c[0] * DR * DT for c in CELLS), 3 * math.pi / 4)
ALT = ("Two panels. (a) A rectangle in the plane of r and theta, cut into 4 by 6 equal cells. (b) A quarter of a ring between "
       "the circles of radius 1 and 2, cut into 24 curved cells. A dashed rectangle lies over each curved cell and nearly "
       "agrees with it.")


@figure("n20-arco-pieces", size=(FULL * 0.95, 3.1), panels=2, share=False, ratios=(1, 2), alt=ALT)
def draw(one, two):
    for n, c in enumerate(CELLS):
        k = 0.65 if (n // NT + n) % 2 else 0.85
        one.region(around(c), color="accent", k=k)
        (r0, t0), (r1, t1) = around(c)[0], around(c)[2]
        arc = np.linspace(t0, t1, 9)
        two.region([f(r0, t) for t in arc] + [f(r1, t) for t in arc[::-1]], color="accent", k=k)
        two.path([linear(c, *p) for p in around(c)], closed=True, color="ink", width=0.7, dash="dashed")
    one.axes(0, 2, 0, math.pi / 2, xlabel="r", ylabel=r"\theta", xticks=(1, 2), yticks=(math.pi / 4, math.pi / 2),
             yticklabels=(r"\frac{\pi}{4}", r"\frac{\pi}{2}"), over=0.25)
    two.axes(0, 2, 0, 2, xlabel="x", ylabel="y", xticks=(1, 2), yticks=(1, 2), over=0.25)
    for i in range(NR + 1):
        one.segment((1 + i * DR, 0), (1 + i * DR, math.pi / 2), color="accent", width=0.6)
        two.path([f(1 + i * DR, t) for t in np.linspace(0, math.pi / 2, 41)], color="accent", width=0.4)
    for j in range(NT + 1):
        one.segment((1, j * DT), (2, j * DT), color="accent", width=0.6)
        two.segment(f(1, j * DT), f(2, j * DT), color="accent", width=0.4)
