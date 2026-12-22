"""N9, Chapter 6, fig:pwv-sound. The sound of the unit ball in R^3 and of the unit disc in R^2 at the distance 5.

In R^3 the value is (1 - (5 - t)^2)/20 for 4 < t < 6. In R^2 the integral over the disc uses polar coordinates around
the listener with rho = t sin(a), and the midpoint rule. The program checks the values of ex:pwv-flat-sound.
"""

import math

from mhb.figlib import FULL, figure

D = 5.0


def space(t):
    return max(0.0, (1 - (D - t) ** 2) / (4 * D))


def plane(t, n=3000):
    if t <= D - 1:
        return 0.0
    a0, a1 = math.asin((D - 1) / t), math.asin(min(1.0, (D + 1) / t))
    total = 0.0
    for i in range(n):
        rho = t * math.sin(a0 + (a1 - a0) * (i + 0.5) / n)
        c = (rho * rho + D * D - 1) / (2 * rho * D)
        total += 2 * rho * math.acos(max(-1.0, min(1.0, c)))
    return total * (a1 - a0) / n / (2 * math.pi)


assert space(5) == 0.05 and space(3.9) == space(6.1) == 0
for t, v in ((5, 0.1736), (6, 0.1828), (10, 0.0580), (20, 0.0258)):
    assert abs(plane(t) - v) < 6e-5

ALT = ("Two curves against the time from 0 to 16. The curve for the plane is 0 up to time 4, rises to 0.215 near "
       "time 5.6 and then falls slowly, to 0.03 at time 16. The curve for space is a low arch between the times "
       "4 and 6 with the top 0.05 at time 5, and is 0 at all other times.")


@figure("n9-pwv-sound", size=(FULL * 0.85, 2.1), aspect="auto", alt=ALT)
def draw(c):
    c.axes(0, 16, 0, 0.23, xlabel="t", ylabel="u", xticks=[4, 5, 6, 10, 15], yticks=[0.05, 0.1, 0.2],
           over=0.012, zero="")
    ts = [4 + 2.2 * (i / 90) ** 2 for i in range(91)] + [6.2 + 9.8 * i / 80 for i in range(1, 81)]
    c.path([(0, 0)] + [(t, plane(t)) for t in ts], color="series2", width=1.2, dash="dashed")
    arch = [(4 + i / 30, space(4 + i / 30)) for i in range(61)]
    c.path([(0, 0), (4, 0)] + arch + [(16, 0)], color="series1", width=1.4)
    c.label((8.2, plane(8.2)), r"\mathbb{R}^2", pos="above right", size="footnotesize", color="series2", gap=3)
    c.label((5.75, space(5.75) + 0.008), r"\mathbb{R}^3", pos="right", size="footnotesize", color="series1", gap=4)
