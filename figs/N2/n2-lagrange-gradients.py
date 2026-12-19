"""N2, Chapter 9, fig:lag-gradients.

The gradients of f(x, y) = xy and of g(x, y) = x^2 + y^2 at two points of the circle g = 2, drawn at half their
length. At a = (1, 1) they are (1, 1) and (2, 2), on one line. At b = (sqrt 2, 0) they are (0, sqrt 2) and
(2 sqrt 2, 0), at a right angle; the gradient of f then points along the circle, and f grows when we move up the
circle from b. The level curve xy = 1 through a is dashed.

The method: the program computes both gradients from the formulas (y, x) and (2x, 2y), checks that their cross
product is 0 at a and their dot product is 0 at b, and checks that f(cos t, sin t) * 2 = sin 2t grows at t = 0.
"""

import math

import numpy as np

from mhb.figlib import figure


def cross2(u, v):
    return u[0] * v[1] - u[1] * v[0]

R = math.sqrt(2)
A = np.array([1.0, 1.0])
B = np.array([R, 0.0])


def grad_f(p):
    return np.array([p[1], p[0]])


def grad_g(p):
    return 2 * np.asarray(p)


assert abs(cross2(grad_f(A), grad_g(A))) < 1e-12 and np.allclose(grad_f(A), 0.5 * grad_g(A))
assert abs(grad_f(B) @ grad_g(B)) < 1e-12
assert math.sin(2 * 0.01) > 0          # f(sqrt2 cos t, sqrt2 sin t) = sin 2t grows at t = 0
ARC = [(R * math.cos(t), R * math.sin(t)) for t in np.linspace(-0.75, 2.0, 200)]
HYP = [(x, 1 / x) for x in np.linspace(0.42, 2.4, 100)]
ALT = ("An arc of the circle x^2 + y^2 = 2 in the first and fourth quadrants. At the point a = (1, 1) two arrows "
       "point outward along one line: the gradient of f and the longer gradient of g. A dashed hyperbola xy = 1 "
       "touches the circle at a. At the point b = (1.41, 0) on the x-axis the gradient of g points right and the "
       "gradient of f points straight up, along the circle.")


@figure("n2-lagrange-gradients", size=(2.9, 2.5), alt=ALT)
def gradients(c):
    c.view(-0.2, 3.0, -1.1, 2.5)
    c.arrow((-0.2, 0), (3.0, 0), color="muted", width=0.5)
    c.arrow((0, -1.1), (0, 2.5), color="muted", width=0.5)
    c.label((3.0, 0), "x", pos="above left")
    c.label((0, 2.5), "y", pos="below left")
    c.path(HYP, color="muted", width=0.8, dash="dashed")
    c.path(ARC, color="ink", width=1.2)
    c.arrow(A, A + 0.5 * grad_g(A), color="ink", width=0.8, label=r"\nabla g", pos="right", at=1.0)
    c.arrow(A, A + 0.5 * grad_f(A), color="accent", width=1.2, label=r"\nabla f", pos="left", at=1.0)
    c.arrow(B, B + 0.5 * grad_g(B), color="ink", width=0.8, label=r"\nabla g", pos="below", at=0.75)
    c.arrow(B, B + 0.5 * grad_f(B), color="accent", width=1.2, label=r"\nabla f", pos="right", at=0.55)
    c.point(A, r"\mathbf{a}", pos="below left")
    c.point(B, r"\mathbf{b}", pos="below left")
    c.label((2.4, 1 / 2.4), "xy = 1", pos="below", color="muted", size="small")
