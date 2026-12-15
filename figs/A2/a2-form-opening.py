"""A2, Chapter 10, fig:form-opening. The level curves Q = 1 and Q = -1 of three quadratic forms on R^2.

Panel (a): x^2 + y^2, a circle for Q = 1 and nothing for Q = -1. Panel (b): x^2 - y^2, two hyperbolas with the
isotropic lines y = x and y = -x. Panel (c): 2xy, the same picture turned by 45 degrees, with the axes as isotropic
lines. The method: the program checks that each drawn point has the right value of Q, and that 2xy = u^2 - v^2 with
u = (x + y)/sqrt 2 and v = (x - y)/sqrt 2.
"""

import numpy as np

from mhb.figlib import FULL, figure, style

W = 2.6
t = np.linspace(-1.65, 1.65, 121)
s = np.linspace(0, 2 * np.pi, 241)
r2 = np.sqrt(2)


def turn(x, y):
    """The point with u = x, v = y in the coordinates u = (x + y)/sqrt 2, v = (x - y)/sqrt 2."""
    return (x + y) / r2, (x - y) / r2


FORMS = {
    "a": lambda x, y: x * x + y * y,
    "b": lambda x, y: x * x - y * y,
    "c": lambda x, y: 2 * x * y,
}
x, y = np.cosh(t), np.sinh(t)
assert np.allclose(FORMS["b"](x, y), 1) and np.allclose(FORMS["b"](y, x), -1)
X, Y = turn(x, y)
assert np.allclose(FORMS["c"](X, Y), 1)
X, Y = turn(y, x)
assert np.allclose(FORMS["c"](X, Y), -1)

ALT = ("Three panels. Left: a coloured unit circle. Middle: two coloured hyperbola branches opening left and right, "
       "two black dashed branches opening up and down, and two grey diagonal lines between them. Right: the middle "
       "picture turned by 45 degrees, with the grey lines along the axes.")


def hyperbolas(cv, f):
    for sign in (1, -1):
        cv.path(list(zip(*f(sign * np.cosh(t), np.sinh(t)))), color="accent", width=style.CURVE)
        cv.path(list(zip(*f(np.sinh(t), sign * np.cosh(t)))), color="ink", width=style.VECTOR, dash="dashed")


@figure("a2-form-opening", size=(FULL, 1.95), panels=3, alt=ALT)
def opening(a, b, c):
    for cv in (a, b, c):
        cv.view(-W, W, -W, W)
    a.path(list(zip(np.cos(s), np.sin(s))), color="accent", width=style.CURVE, closed=True)
    a.point((0, 0), r=1.2, color="muted")
    a.caption = "$x^2 + y^2$"
    b.line((0, 0), (1, 1), color="muted")
    b.line((0, 0), (1, -1), color="muted")
    hyperbolas(b, lambda x, y: (x, y))
    b.caption = "$x^2 - y^2$"
    c.line((0, 0), (1, 0), color="muted")
    c.line((0, 0), (0, 1), color="muted")
    hyperbolas(c, turn)
    c.caption = "$2xy$"
