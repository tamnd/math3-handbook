"""C8, Chapter 1, fig:nwtn-period. The period of the pendulum against its amplitude.

For q'' = -sin q and the amplitude A the period is T(A) = 4 K(sin(A/2)), with the complete elliptic integral
K(k) = pi/(2 agm(1, sqrt(1 - k^2))). The program computes K by the arithmetic-geometric mean and again by the
midpoint rule on 4 * int_0^{pi/2} d phi / sqrt(1 - k^2 sin^2 phi). It asserts T(pi/2) = 7.416299, the values
T(0.1) = 6.287115 and T(1) = 6.699976, and it checks T(pi/2) by a Runge-Kutta run: started at q = pi/2 at rest, the
pendulum reaches q = 0 after T/4.
"""

import math

import numpy as np
from nwtnkit import rk4_step

from mhb.figlib import figure, style


def agm(a, b):
    for _ in range(40):
        a, b = (a + b) / 2, math.sqrt(a * b)
    return a


def T(A):
    return 2 * math.pi / agm(1.0, math.cos(A / 2))


def T_quad(A, n=20000):
    k = math.sin(A / 2)
    h = (math.pi / 2) / n
    return 4 * h * sum(1 / math.sqrt(1 - (k * math.sin((i + 0.5) * h)) ** 2) for i in range(n))


assert abs(T(math.pi / 2) - 7.416299) < 5e-7
assert abs(T(0.1) - 6.287115) < 5e-7 and abs(T(1.0) - 6.699976) < 5e-7
for A in (0.1, 1.0, math.pi / 2, 3.0):
    assert abs(T(A) - T_quad(A)) < 1e-9


def field(z):
    return np.array([z[1], -math.sin(z[0])])


z, h, t = np.array([math.pi / 2, 0.0]), 1e-4, 0.0
while z[0] > 0:
    zn = rk4_step(field, z, h)
    if zn[0] <= 0:
        t += h * z[0] / (z[0] - zn[0])
        break
    z, t = zn, t + h
assert abs(4 * t - 7.416299) < 1e-5

AS = np.linspace(0.0, 3.0, 151)

ALT = ("A rising curve over the amplitude from 0 to 3. It starts at the height 2 pi, marked by a dashed level line, "
       "and grows faster and faster. Dots mark the amplitudes 0.1, 1 and pi over 2, the last at the height 7.416.")


@figure("c8-nwtn-period", size=(4.4, 2.4), aspect="auto", alt=ALT)
def period(c):
    c.axes(0, 3.2, 6.0, 16.5, xlabel="A", ylabel="T", xticks=(1, 2, 3), yticks=(8, 10, 12, 14, 16),
           origin=(0, 6.0), zero="")
    c.segment((0, 2 * math.pi), (3.2, 2 * math.pi), color="muted", width=style.CTRL, dash="dashed")
    c.label((3.2, 2 * math.pi), r"2\pi", pos="above left", size="footnotesize", gap=2)
    c.curve([(float(a), T(a)) for a in AS])
    for a in (0.1, 1.0):
        c.point((a, T(a)), color="ink", r=1.7)
    c.point((math.pi / 2, T(math.pi / 2)), r"7.416", pos="above left", color="ink", r=1.7, size="footnotesize")
