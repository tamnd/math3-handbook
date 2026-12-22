"""C8, Chapter 9, fig:hjac-two-centers. Two orbits of a unit mass around two fixed centers.

The centers (-1, 0) and (1, 0) have the strengths 0.2 and 1. (a) From (2, 0) with the velocity (0.4, 0.8), up to
t = 20: cosh xi <= 2.152996 and cos eta >= 0.458301. (b) From (2.2, 0) with the velocity (0, 1.1), up to t = 40:
1.926074 <= cosh xi <= 2.2. The program asserts that E and F of eq:hjac-two-centers-f are constant to 1e-8 along the
Runge-Kutta solutions, and that the bounds are the zeros of the separated right sides.
"""

import math

import numpy as np
from hjackit import motion, spread

from mhb.figlib import figure, style

K1, K2 = 0.2, 1.0


def force(x, y):
    a, b = math.hypot(x + 1, y) ** 3, math.hypot(x - 1, y) ** 3
    return -K1 * (x + 1) / a - K2 * (x - 1) / b, -K1 * y / a - K2 * y / b


def run(x, v, t1, n):
    z = motion(force, x, v, t1, n)
    X, Y, P, Q = z.T
    r1, r2 = np.hypot(X + 1, Y), np.hypot(X - 1, Y)
    E = (P * P + Q * Q) / 2 - K1 / r1 - K2 / r2
    F = ((X * Q - Y * P) ** 2 + P * P) / 2 + X * (K1 / r1 - K2 / r2)
    assert spread(E) < 1e-8 and spread(F) < 1e-8
    return z, float(E[0]), float(F[0]), (r1 + r2) / 2, (r1 - r2) / 2


A, EA, FA, CHA, COA = run((2, 0), (0.4, 0.8), 20, 10000)
B, EB, FB, CHB, COB = run((2.2, 0), (0, 1.1), 40, 20000)
assert abs(EA + 2 / 3) < 1e-12 and abs(FA + 0.506667) < 5e-7
assert abs(EB + 0.290833) < 5e-7 and abs(FB - 1.232367) < 5e-7


def xi(z, e, f):
    return e * z * z + 1.2 * z - f


assert abs(xi(2.152996, EA, FA)) < 2e-6 and abs(FA + 0.8 * 0.458301 - EA * 0.458301 ** 2) < 2e-6
assert abs(xi(1.926074, EB, FB)) < 2e-6 and abs(xi(2.2, EB, FB)) < 1e-9
assert CHA.max() < 2.152997 and COA.min() > 0.4583 and CHB.min() > 1.926074 and CHB.max() < 2.200001


def ellipse(ch):
    return [(ch * math.cos(t), math.sqrt(ch * ch - 1) * math.sin(t)) for t in np.linspace(0, 2 * math.pi, 161)]


def branch(co, top):
    """The branch cos eta = co, |y| <= top."""
    s = math.sqrt(1 - co * co)
    m = math.asinh(top / s)
    return [(co * math.cosh(x), s * math.sinh(x)) for x in np.linspace(-m, m, 121)]


ALT = ("Two panels with two dots, the centers. On the left a curve winds about the right dot; it stays inside a dashed "
       "ellipse and to the right of a dashed branch of a hyperbola that passes between the dots. On the right a curve "
       "runs round both dots several times between two dashed ellipses.")


@figure("c8-hjac-two-centers", size=(5.3, 2.4), panels=2, alt=ALT)
def two_centers(a, b):
    a.path(ellipse(2.152996), color="muted", width=style.VECTOR, dash="dashed", closed=True)
    a.path(branch(0.458301, 2.05), color="muted", width=style.VECTOR, dash="dashed")
    a.path([(float(x), float(y)) for x, y in A[::25, :2]], color="accent", width=style.VECTOR)
    for ch in (1.926074, 2.2):
        b.path(ellipse(ch), color="muted", width=style.VECTOR, dash="dashed", closed=True)
    b.path([(float(x), float(y)) for x, y in B[::40, :2]], color="accent", width=style.VECTOR)
    for c in (a, b):
        c.point((-1, 0), "k_1", pos="below", color="ink", r=1.6)
        c.point((1, 0), "k_2", pos="below", color="ink", r=2.6)
