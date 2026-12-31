"""C24, Chapter 2, fig:ctrb-ellipses. The states that the double integrator reaches from 0 with energy at most 1.

For A = [[0, 1], [0, 0]] and B = (0, 1) the Gramian is W_T = [[T^3/3, T^2/2], [T^2/2, T]], and the set of the states
x(T) with int_0^T u^2 <= 1 is the ellipse x^T W_T^{-1} x <= 1 (Theorem thm:ctrb-energy). With the Cholesky factor
W_T = L L^T the boundary is L (cos a, sin a). The program checks the Gramian against a Simpson sum of the integrand,
the boundary points against the equation, and the inverse at T = 1, [[12, -6], [-6, 4]].
"""

import math

import numpy as np

from mhb.figlib import figure

TS = (0.5, 1.0, 1.5, 2.0)


def gramian(T):
    return np.array([[T**3 / 3, T**2 / 2], [T**2 / 2, T]])


def simpson(T, n=200):
    s = np.linspace(0, T, n + 1)
    w = np.ones(n + 1)
    w[1:-1:2], w[2:-1:2] = 4, 2
    vals = [np.outer((x, 1.0), (x, 1.0)) for x in s]
    return sum(wi * v for wi, v in zip(w, vals)) * T / (3 * n)


def boundary(T, n=181):
    L = np.linalg.cholesky(gramian(T))
    a = np.linspace(0, 2 * math.pi, n)
    return (L @ np.stack([np.cos(a), np.sin(a)])).T


for T in TS:
    assert np.allclose(simpson(T), gramian(T), atol=1e-12)
    Wi = np.linalg.inv(gramian(T))
    assert all(abs(p @ Wi @ p - 1) < 1e-10 for p in boundary(T))
assert np.allclose(np.linalg.inv(gramian(1.0)), [[12, -6], [-6, 4]])
assert abs(np.abs(boundary(2.0)[:, 0]).max() - math.sqrt(8 / 3)) < 1e-3

ALT = ("Axes with the position x_1 across and the velocity x_2 up, both from -2 to 2. Four nested ellipses with the "
       "centre 0, for T = 0.5, 1, 1.5 and 2. Each ellipse is tilted, with its long axis from the lower left to the "
       "upper right. The smallest one is thin and nearly vertical; the larger ones are wider in the direction of x_1.")


@figure("c24-ctrb-ellipses", size=(3.0, 3.0), aspect="equal", alt=ALT)
def ellipses(a):
    a.view(-2.3, 2.5, -2.3, 2.5)
    a.axes(-2.0, 2.0, -2.0, 2.0, xlabel="x_1", ylabel="x_2", xticks=[-1, 1], yticks=[-1, 1], over=0.2,
           bare=("x-1", "y-1", "0"))
    a.label((-1, 0), "-1", pos="above", gap=3)
    a.label((0, -1), "-1", pos="right", gap=3)
    for T in TS:
        a.curve(boundary(T), color="accent" if T == 2.0 else "ink", width=0.8)
    for T in (2.0,):
        p = boundary(T)[np.argmax(boundary(T)[:, 1])]
        a.label(p, f"T = {T:g}", pos="above", gap=2)
