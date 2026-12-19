"""N6, Chapter 11, fig:cvar-ball-volume. The volume of the unit ball and the area of the unit sphere against n.

omega_n = pi^(n/2) / Gamma(n/2 + 1) is the volume of the unit ball of R^n, and sigma(S^(n-1)) = n omega_n the area of
the unit sphere. Both are drawn for n = 1, ..., 20. The volume is largest at n = 5, omega_5 = 8 pi^2 / 15, about 5.264,
and the area at n = 7, about 33.07. Both tend to 0.

The program checks the recurrence omega_n = 2 pi omega_(n-2) / n, the values omega_5, omega_6 = pi^3 / 6, about 5.168,
and the places of the two maxima.
"""

import math

from mhb.figlib import FULL, figure

NS = list(range(1, 21))
W = {n: math.pi ** (n / 2) / math.gamma(n / 2 + 1) for n in range(0, 21)}
for n in range(2, 21):
    assert abs(W[n] - 2 * math.pi * W[n - 2] / n) < 1e-12
assert abs(W[5] - 8 * math.pi ** 2 / 15) < 1e-12 and abs(W[5] - 5.264) < 1e-3
assert abs(W[6] - math.pi ** 3 / 6) < 1e-12 and abs(W[6] - 5.168) < 1e-3
assert max(NS, key=lambda n: W[n]) == 5 and max(NS, key=lambda n: n * W[n]) == 7
assert abs(7 * W[7] - 33.07) < 1e-2 and W[20] < 0.03

ALT = ("A graph against the dimension n from 1 to 20 with two rows of dots. The lower row, the volume of the unit "
       "ball, rises from 2 to a peak of about 5.26 at n = 5 and falls toward 0. The upper row, the area of the unit "
       "sphere, rises to about 33 at n = 7 and then falls.")


@figure("n6-cvar-ball-volume", size=(FULL, 2.0), aspect="auto", alt=ALT)
def ball(c):
    c.axes(0, 20.5, 0, 35, xlabel="n", ylabel=r"\omega_n, \ n \, \omega_n", xticks=[5, 7, 10, 15, 20], yticks=[5, 10, 20, 30], over=0.6)
    c.path([(n, W[n]) for n in NS], color="series1", width=0.7)
    c.path([(n, n * W[n]) for n in NS], color="series2", width=0.7)
    for n in NS:
        c.point((n, W[n]), color="series1", r=1.4)
        c.point((n, n * W[n]), color="series2", r=1.4)
    c.label((11, W[11] + 1.5), r"\omega_n", pos="above right", color="series1")
    c.label((11, 11 * W[11]), r"\sigma(S^{n-1}) = n \, \omega_n", pos="above right", color="series2")
