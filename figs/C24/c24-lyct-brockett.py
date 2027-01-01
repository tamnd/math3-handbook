"""C24, Chapter 5, fig:lyct-brockett. Velocities of the unicycle near the heading 0 (Section 5.7).

At a state with heading theta the velocity in the plane is u1 (cos theta, sin theta). For |theta| <= 0.3 and
|u1| <= 1 these velocities fill two sectors of the unit disc around the first axis, with |y'| <= |x'| tan(0.3).
The program checks this inequality on a grid of (theta, u1), and checks that the marked sideways velocity
(0, 0.55) is outside both sectors.
"""

import math

import numpy as np

from mhb.figlib import figure

TH0 = 0.3
for th in np.linspace(-TH0, TH0, 31):
    for u1 in np.linspace(-1, 1, 41):
        vx, vy = u1 * math.cos(th), u1 * math.sin(th)
        assert abs(vy) <= abs(vx) * math.tan(TH0) + 1e-12
E = (0.0, 0.55)
assert abs(E[1]) > abs(E[0]) * math.tan(TH0)

ARC = [(math.cos(a), math.sin(a)) for a in np.linspace(-TH0, TH0, 40)]
RIGHT = [(0.0, 0.0)] + ARC
LEFT = [(-p, -q) for p, q in RIGHT]

ALT = ("Axes x' across and y' up. Two thin shaded sectors of the unit disc, with half angle 0.3, open to the right "
       "and to the left of the origin along the x' axis. A hollow dot on the y' axis at height 0.55, labeled "
       "(0, epsilon), lies outside both sectors.")


@figure("c24-lyct-brockett", size=(3.2, 2.0), aspect="auto", alt=ALT)
def brockett(a):
    a.view(-1.45, 1.45, -0.85, 0.95)
    a.region(RIGHT, color="accent")
    a.region(LEFT, color="accent")
    a.axes(-1.3, 1.3, -0.75, 0.85, xlabel="x'", ylabel="y'", xticks=[-1, 1], yticks=[], over=0.15)
    a.point(E, hollow=True)
    a.label(E, r"(0, \varepsilon)", pos="right", gap=4)
