"""N2, Chapter 10, fig:mult-centre-of-mass.

The half disc D = {x^2 + y^2 <= 1, y >= 0} with constant density. Its area is pi/2, the moment about the x-axis is
the integral of y over D, which is 2/3, so its centre of mass is (0, 4/(3 pi)) = (0, 0.4244). The plate balances on
a knife edge along the line y = 4/(3 pi).

The method: the program computes the area and the moment with the midpoint rule on 1000 x 500 squares, and checks
that the moment of y - 4/(3 pi) over D is 0.
"""

import math

import numpy as np

from mhb.figlib import figure

YBAR = 4 / (3 * math.pi)
mx = (np.arange(1000) + 0.5) / 500 - 1
my = (np.arange(500) + 0.5) / 500
X, Y = np.meshgrid(mx, my)
IN = X ** 2 + Y ** 2 <= 1
dA = 1 / 500 ** 2
assert abs(IN.sum() * dA - math.pi / 2) < 2e-3
assert abs((Y * IN).sum() * dA - 2 / 3) < 2e-3
assert abs(((Y - YBAR) * IN).sum() * dA) < 2e-3
ALT = ("A shaded half disc of radius 1 above the x-axis. A dashed horizontal line crosses it at the height 4/(3 pi), "
       "about 0.42, and the centre of mass is marked on the y-axis at that height.")


@figure("n2-centre-of-mass", size=(2.8, 1.8), alt=ALT)
def com(c):
    c.axes(-1.2, 1.2, 0, 1.15, xticks=[-1, 1], yticks=())
    t = np.linspace(0, math.pi, 121)
    c.region([(math.cos(s), math.sin(s)) for s in t], color="accent", k=0.85, edge="ink")
    c.segment((-1.15, YBAR), (1.15, YBAR), color="muted", dash="dashed", width=0.6)
    c.point((0, YBAR), color="accent")
    c.label((0, YBAR), r"\big(0, \tfrac{4}{3\pi}\big)", pos="above right", size="small", color="accent")
