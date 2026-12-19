"""N2, Chapter 5, fig:chain-curve.

A function along a curve: f(x, y) = x^2 + 2 y^2 on the unit circle gamma(t) = (cos t, sin t). (a) Level curves of f,
the circle, and at gamma(pi/4) the gradient and the velocity. (b) The graph of phi(t) = f(gamma(t)) = 1 + sin^2 t on
[0, 2 pi] with its tangent at pi/4.

The method: the program checks that phi(t) = 1 + sin^2 t at sample points, and that the slope of phi at pi/4 by a
central difference equals grad f . gamma' = 1.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure


def f(x, y):
    return x * x + 2 * y * y


def phi(t):
    return f(math.cos(t), math.sin(t))


for t in np.linspace(0, 2 * math.pi, 50):
    assert abs(phi(t) - (1 + math.sin(t) ** 2)) < 1e-12
T0 = math.pi / 4
P0 = np.array([math.cos(T0), math.sin(T0)])
GRAD = np.array([2 * P0[0], 4 * P0[1]])
VEL = np.array([-math.sin(T0), math.cos(T0)])
assert abs(GRAD @ VEL - 1) < 1e-12
h = 1e-6
assert abs((phi(T0 + h) - phi(T0 - h)) / (2 * h) - 1) < 1e-8
ALT = ("Two panels. On the left, nested ellipses x^2 + 2y^2 = c for several c and the unit circle in colour. At "
       "the point of the circle at angle pi/4, an arrow shows the gradient of f, pointing up and to the right, and "
       "another arrow shows the velocity of the circle, pointing up and to the left. On the right, the graph of "
       "phi(t) = 1 + sin^2 t for t from 0 to 2 pi, a wave between 1 and 2, with a tangent line of slope 1 at "
       "t = pi/4.")


@figure("n2-chain-curve", size=(FULL, 2.2), panels=2, alt=ALT)
def chain_curve(a, b):
    a.view(-1.75, 1.75, -1.6, 1.6)
    s = np.linspace(0, 2 * math.pi, 145)
    for cval in (0.5, 1.0, 1.5, 2.0, 2.5):
        a.path([(math.sqrt(cval) * math.cos(u), math.sqrt(cval / 2) * math.sin(u)) for u in s], color="muted",
               width=0.5, closed=True)
    a.circle((0, 0), 1, color="accent", width=1.2)
    a.arrow(P0, P0 + 0.25 * GRAD, label=r"\nabla f", pos="right", width=0.9)
    a.arrow(P0, P0 + 0.6 * VEL, color="accent", width=0.9)
    a.label((P0[0] + 0.6 * VEL[0], 1.38), r"\boldsymbol{\gamma}'", pos="center", color="accent")
    a.point(P0)
    a.label((0.75, -1.35), r"\boldsymbol{\gamma}", pos="center", color="accent")
    a.caption = "the plane"
    b.axes(0, 2 * math.pi, 0, 2.2, xlabel="t", ylabel=r"\varphi", xticks=(math.pi / 2, math.pi, 3 * math.pi / 2,
           2 * math.pi), xticklabels=(r"\pi/2", r"\pi", r"3\pi/2", r"2\pi"), yticks=(1, 2))
    b.function(lambda t: 1 + math.sin(t) ** 2, 0, 2 * math.pi)
    b.segment((T0 - 0.55, phi(T0) - 0.55), (T0 + 0.55, phi(T0) + 0.55), color="ink", width=0.7)
    b.point((T0, phi(T0)))
    b.label((T0 + 0.55, phi(T0) + 0.55), r"\text{slope } 1", pos="above", size="footnotesize")
    b.caption = r"$\varphi(t) = 1 + \sin^2 t$"
