"""A1, Chapter 13, fig:condition-ellipse. The condition number is the ratio of the axes of the ellipse.

Left: A = [[3, 0], [4, 5]] maps the unit circle to an ellipse with axes 3 sqrt 5 and sqrt 5, so kappa(A) = 3. Right:
B = R(30 deg) diag(6, 0.15) R(-50 deg), where R(t) turns by t, maps it to a thin ellipse with kappa(B) = 40: a
direction of x is cut down 40 times more than another, and a small error in b along that short axis is a large error
in x = B^{-1} b. The method: the program computes the singular values with svd_checked and checks both ratios.
"""

import math

import numpy as np
from c13kit import axes2, circle_pts, image, svd_checked

from mhb.figlib import FULL, figure, style


def R(deg):
    t = math.radians(deg)
    return np.array([[math.cos(t), -math.sin(t)], [math.sin(t), math.cos(t)]])


A = np.array([[3.0, 0.0], [4.0, 5.0]])
B = R(30) @ np.diag([6.0, 0.15]) @ R(-50)
SA, UA, VA = svd_checked(A)
SB, UB, VB = svd_checked(B)
assert np.isclose(SA[0] / SA[1], 3) and np.isclose(SB[0] / SB[1], 40)
ALT = ("Two ellipses that are images of the unit circle. The left one is broad and stands almost upright, with axes "
       "in ratio 3. The right one is a thin needle, with axes in ratio 40.")


@figure("a1-condition-ellipse", size=(FULL, 2.4), panels=2, alt=ALT)
def condition(a, b):
    for c, M, s, u, name in ((a, A, SA, UA, "A"), (b, B, SB, UB, "B")):
        c.view(-7.2, 7.2, -7.2, 7.2)
        axes2(c, 7.2)
        c.curve(circle_pts(), color="muted", width=style.CTRL)
        c.curve(image(M, circle_pts()))
        c.arrow((0, 0), s[0] * u[:, 0], color="accent", label=r"\sigma_1\mathbf{u}_1", pos="right")
        c.arrow((0, 0), s[1] * u[:, 1], color="ink")
        c.caption = rf"$\kappa({name}) = \sigma_1/\sigma_2 = {s[0] / s[1]:.0f}$"
