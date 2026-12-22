"""C8, Chapter 2, fig:lagm-constraint. The constraint force along a motion of the spherical pendulum.

With m = g = l = 1 the bob starts at theta = 1.25, phi = 0 with the velocity 0.45 along the circle of latitude. The
motion comes from x'' = -e + R with the force R of eq:lagm-multiplier-system (Runge-Kutta, step 0.002). The program
asserts that |x| = 1 to 1e-9, that R is normal to the velocity to 1e-10 at every computed point, and that the longest
of the five arrows belong to the lowest points.
"""

import math

import numpy as np
from lagmkit import rk4, spherical, tension

from mhb.figlib import figure, style

T0 = 1.25
H = 0.002
RUN = rk4(spherical, [math.sin(T0), 0, -math.cos(T0), 0, 0.45, 0], H, 3300)
X, V = RUN[:, :3], RUN[:, 3:]
RS = np.array([tension(x, v) for x, v in zip(X, V)])
assert np.max(np.abs(np.linalg.norm(X, axis=1) - 1)) < 1e-9
assert np.max(np.abs(np.sum(RS * V, axis=1))) < 1e-10
IDX = [0, 550, 1010, 2050, 2800]
SIZE = [np.linalg.norm(RS[i]) for i in IDX]
order_low = sorted(range(5), key=lambda k: X[IDX[k], 2])
order_big = sorted(range(5), key=lambda k: -SIZE[k])
assert order_low == order_big
SCALE = 0.27

ALT = ("The lower half of a sphere, drawn with its rim and thin circles. A curve swings through the bowl from side to "
       "side. At five points of the curve an arrow points along a thin line towards the center of the sphere. The "
       "arrows at the low points are about three times as long as those near the rim.")


@figure("c8-lagm-constraint", size=(4.2, 2.6), view=(-65, 24), alt=ALT)
def constraint(c):
    ts = np.linspace(0, 2 * math.pi, 91)
    for th in (0.4, 0.8, 1.2, math.pi / 2):
        c.path([(math.sin(th) * math.cos(t), math.sin(th) * math.sin(t), -math.cos(th)) for t in ts], color="light",
               width=style.CONSTR, closed=True)
    for ph in np.arange(0, math.pi, math.pi / 6):
        c.path([(math.sin(a) * math.cos(ph), math.sin(a) * math.sin(ph), -math.cos(a))
                for a in np.linspace(-math.pi / 2, math.pi / 2, 61)], color="light", width=style.CONSTR)
    c.curve([tuple(p) for p in X[::15]])
    for i in IDX:
        c.segment(tuple(X[i]), (0, 0, 0), color="muted", width=style.CONSTR, dash="dashed")
        c.arrow(tuple(X[i]), tuple(X[i] + SCALE * RS[i]), color="ink", width=style.VECTOR)
        c.point(tuple(X[i]), color="ink", r=1.7)
    k = IDX[order_big[0]]
    c.label(tuple(X[k] + SCALE * RS[k]), r"\mathbf{R}", pos="right", gap=4)
    c.point((0, 0, 0), color="ink", r=1.5)
