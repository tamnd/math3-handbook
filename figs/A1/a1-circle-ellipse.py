"""A1, Chapter 13, fig:circle-ellipse. Every matrix maps the unit circle to an ellipse.

A = [[3, 0], [4, 5]] is not symmetric. (a) The unit circle with the right singular vectors v1 = (1, 1)/sqrt 2 and
v2 = (-1, 1)/sqrt 2, at a right angle. (b) Its image: the ellipse whose axes are A v1 = sigma1 u1 and A v2 =
sigma2 u2, at a right angle again, with sigma1 = 3 sqrt 5 and sigma2 = sqrt 5; the unit circle in grey at the scale
of (b). (c) The length |A x| for x = (cos t, sin t), t from 0 to pi: its largest value sigma1 is at t = pi/4 (x = v1)
and its smallest value sigma2 at t = 3 pi/4 (x = v2). The method: the program finds the SVD with svd_checked, checks
these numbers, maps 200 points of the circle by A, and computes |A x| at 361 angles.
"""

import math

import numpy as np
from c13kit import axes2, circle_pts, image, svd_checked

from mhb.figlib import FULL, figure, style

A = np.array([[3.0, 0.0], [4.0, 5.0]])
S, U, V = svd_checked(A)
assert np.allclose(S, (3 * np.sqrt(5), np.sqrt(5)))
assert np.allclose(V[:, 0], np.array([1, 1]) / np.sqrt(2)) and np.allclose(U[:, 0], np.array([1, 3]) / np.sqrt(10))
assert np.allclose(V[:, 1], np.array([-1, 1]) / np.sqrt(2)) and np.allclose(U[:, 1], np.array([-3, 1]) / np.sqrt(10))
T = np.linspace(0, math.pi, 361)
L = np.array([np.linalg.norm(A @ (math.cos(t), math.sin(t))) for t in T])
assert abs(L.max() - S[0]) < 1e-12 and abs(T[L.argmax()] - math.pi / 4) < 1e-12
assert abs(L.min() - S[1]) < 1e-12 and abs(T[L.argmin()] - 3 * math.pi / 4) < 1e-12
R = 7.4
ALT = ("Three panels. The unit circle with two perpendicular unit vectors v1 and v2. Its image under A, a tilted "
       "ellipse whose axes are sigma1 u1 and sigma2 u2, again perpendicular. The length of A x against the angle t, "
       "a wave between sqrt 5 and 3 sqrt 5 with its top at pi/4 and its bottom at 3 pi/4.")


@figure("a1-circle-ellipse", size=(FULL, 2.0), panels=3, share=False, aspect="auto", alt=ALT)
def circle(a, b, c):
    a.view(-1.5, 1.5, -1.5, 1.5)
    axes2(a, 1.5)
    a.curve(circle_pts())
    a.arrow((0, 0), V[:, 0], color="accent", label=r"\mathbf{v}_1", pos="above right")
    a.arrow((0, 0), V[:, 1], color="accent", label=r"\mathbf{v}_2", pos="above left")
    a.right_angle((0, 0), V[:, 0], V[:, 1])
    b.view(-R, R, -R, R)
    axes2(b, R)
    b.curve(circle_pts(), color="muted", width=style.CTRL)
    b.curve(image(A, circle_pts()))
    b.helper((0, 0), -S[0] * U[:, 0])
    b.helper((0, 0), -S[1] * U[:, 1])
    b.arrow((0, 0), S[0] * U[:, 0], color="accent", label=r"\sigma_1\mathbf{u}_1", pos="right")
    b.arrow((0, 0), S[1] * U[:, 1], color="accent", label=r"\sigma_2\mathbf{u}_2", pos="left")
    b.right_angle((0, 0), U[:, 0], U[:, 1])
    c.axes(0, math.pi, 0, 7.5, xlabel="t", ylabel=r"\lVert A\mathbf{x}\rVert", xticks=[0, math.pi / 4, math.pi / 2,
           3 * math.pi / 4, math.pi], xticklabels=["0", r"\pi/4", r"\pi/2", r"3\pi/4", r"\pi"],
           yticks=[S[1], S[0]], yticklabels=[r"\sqrt5", r"3\sqrt5"], grid=True)
    c.path(list(zip(T, L)), color="accent", width=style.CURVE)
    c.point((math.pi / 4, S[0]), r"\sigma_1", pos="above", color="accent")
    c.point((3 * math.pi / 4, S[1]), r"\sigma_2", pos="below", color="accent")
    a.caption = "the unit circle, enlarged"
    b.caption = "its image under $A$"
    c.caption = r"$\lVert A\mathbf{x}\rVert$ at $\mathbf{x} = (\cos t, \sin t)$"
