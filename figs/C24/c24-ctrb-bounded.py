"""C24, Chapter 2, fig:ctrb-bounded. The starts from which the oscillator x'' + x = u, |u| <= 1, reaches rest at T.

With x = (x_1, x_2) and b = (0, 1) we have e^{-As} b = (-sin s, cos s), and N_T is the set of the integrals of
e^{-As} b u(s) over [0, T] (equation eq:ctrb-null-set). For the unit vector w = (cos t, sin t) the point of N_T
farthest in the direction w comes from the bang-bang control u = sign(w^T e^{-As} b) = sign(sin(t - s)). The
program computes these points with a midpoint sum, and checks that the sets for T = pi and 2 pi are the discs of
radius 2 and 4, and that the support values for T = pi / 2 are 1 at w = (0, 1), 2 - sqrt(2) at
w = (1, 1) / sqrt(2) and sqrt(2) at w = (-1, 1) / sqrt(2).
"""

import math

import numpy as np

from mhb.figlib import figure

TS = (math.pi / 2, math.pi, 1.5 * math.pi, 2 * math.pi)
K = 20000


def boundary(T, n=181):
    s = (np.arange(K) + 0.5) * T / K
    g = np.stack([-np.sin(s), np.cos(s)])
    pts = []
    for t in np.linspace(0, 2 * math.pi, n):
        u = np.sign(np.sin(t - s))
        pts.append(g @ u * T / K)
    return np.array(pts)


def support(T, w):
    s = (np.arange(K) + 0.5) * T / K
    return float(np.abs(w[0] * -np.sin(s) + w[1] * np.cos(s)).sum() * T / K)


B = {T: boundary(T) for T in TS}
assert np.allclose(np.linalg.norm(B[math.pi], axis=1), 2, atol=1e-3)
assert np.allclose(np.linalg.norm(B[2 * math.pi], axis=1), 4, atol=1e-3)
assert abs(support(math.pi / 2, (0.0, 1.0)) - 1) < 1e-6
r = math.sqrt(0.5)
assert abs(support(math.pi / 2, (r, r)) - (2 - math.sqrt(2))) < 1e-6
assert abs(support(math.pi / 2, (-r, r)) - math.sqrt(2)) < 1e-6
assert all(abs(support(T, (math.cos(a), math.sin(a))) - max(B[T] @ (math.cos(a), math.sin(a)))) < 2e-3
           for T in TS for a in (0.3, 1.9, 4.0))

ALT = ("Axes with x_1 across and x_2 up, both from -4.5 to about 5. Four nested closed convex curves around the origin. "
       "The smallest one, for T = pi/2, is a small curved shape that is not round. The next one is the circle of "
       "radius 2, then a larger oval for T = 3 pi / 2, and the outer one is the circle of radius 4.")


@figure("c24-ctrb-bounded", size=(2.8, 2.8), aspect="equal", alt=ALT)
def bounded(a):
    a.view(-4.8, 5.5, -4.8, 5.1)
    a.axes(-4.5, 5.0, -4.5, 4.7, xlabel="x_1", ylabel="x_2", xticks=[2, 4], yticks=[2, 4], over=0.2,
           bare=("x2", "x4", "y2", "y4", "0"))
    for k in (2, 4):
        a.label((k, 0), str(k), pos="below right", gap=1.5)
        a.label((0, k), str(k), pos="above left", gap=1.5)
    for T in TS:
        a.curve(B[T], color="accent" if T in (math.pi, 2 * math.pi) else "ink", width=0.8)
    a.label((2 * math.cos(1.05), -2 * math.sin(1.05)), r"T = \pi", pos="below right", gap=1.5, color="accent")
    a.label((4 * math.cos(2.4), 4 * math.sin(2.4)), r"T = 2\pi", pos="above left", gap=2, color="accent")
