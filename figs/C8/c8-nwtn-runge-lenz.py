"""C8, Chapter 1, fig:nwtn-runge-lenz. The Runge-Lenz vector at eight times on the running orbit.

For a unit mass with GM = 1 the vector is A = v x M - x/|x|; in the plane, with M = x vy - y vx, it is
A = (vy M - x/r, -vx M - y/r). The program integrates the running orbit by the classical Runge-Kutta method with 4000
steps per period and asserts that A stays equal to (0.44, 0) to 1e-8 at every step. At eight equal times it draws A
from the moving point, and at one point it draws the two terms v x M and -x/|x| whose sum is A.
"""

import math

import numpy as np
from nwtnkit import V0, X0, central, conic, period, rk4

from mhb.figlib import figure, style

T = period(25 / 14)
N = 4000
ORBIT = rk4(central(), [*X0, *V0], T, N)


def lenz(z):
    x, y, vx, vy = z
    r = math.hypot(x, y)
    m = x * vy - y * vx
    return np.array([vy * m - x / r, -vx * m - y / r])


AS = np.array([lenz(z) for z in ORBIT])
assert np.max(np.abs(AS - np.array([0.44, 0.0]))) < 1e-8
TIMES = [k * N // 8 for k in range(8)]
K = TIMES[3]

ALT = ("The running ellipse with its focus on the right. From eight points of the orbit, at equal times, short "
       "accent arrows of the same length all point to the right, along the long axis toward the nearest point of "
       "the orbit. At one point on the upper left two grey arrows, the two terms of the vector, add up to the accent "
       "arrow there.")


@figure("c8-nwtn-runge-lenz", size=(4.4, 3.2), alt=ALT)
def rungelenz(c):
    th = np.linspace(-math.pi, math.pi, 721)
    c.path([tuple(q) for q in conic(1.44, 0.44, th)], color="ink", width=style.VECTOR)
    c.point((0, 0), "F", pos="below", color="ink", r=2.0)
    for k in TIMES:
        z = ORBIT[k]
        p = (float(z[0]), float(z[1]))
        a = AS[k]
        c.point(p, color="ink", r=1.5)
        c.arrow(p, (p[0] + float(a[0]), p[1] + float(a[1])), color="accent", width=style.CURVE)
    z = ORBIT[K]
    x, y, vx, vy = (float(t) for t in z)
    r = math.hypot(x, y)
    m = x * vy - y * vx
    w = (vy * m, -vx * m)
    c.arrow((x, y), (x + w[0], y + w[1]), color="muted", width=style.VECTOR,
            label=r"\mathbf{v} \times \mathbf{M}", pos="above")
    c.arrow((x + w[0], y + w[1]), (x + w[0] - x / r, y + w[1] - y / r), color="muted", width=style.VECTOR)
    c.label((x + w[0] - x / (2 * r), y + w[1] - y / (2 * r)), r"-\mathbf{x}/|\mathbf{x}|", pos="above",
            color="muted", size="footnotesize", gap=7)
    c.label((float(ORBIT[0][0]) + 0.44, 0), r"\mathbf{A}", pos="right", color="accent", size="footnotesize")
