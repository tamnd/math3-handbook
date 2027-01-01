"""C24, Chapter 3, fig:obsv-error. The bound 1/sqrt(lambda_min(M_T)) for the car against the length T of the record.

For A = [[0, 1], [0, 0]] and C = [1, 0] the Gramian is M_T = [[T, T^2/2], [T^2/2, T^3/3]]. The program computes the
least eigenvalue by the formula for 2 x 2 matrices, checks it against numpy and against the value (4 - sqrt 13)/6 at
T = 1, and checks the Gramian itself by a quadrature at a few times.
"""

import math

import numpy as np

from mhb.figlib import figure


def gram(t):
    return np.array([[t, t * t / 2], [t * t / 2, t ** 3 / 3]])


def lam_min(t):
    tr, det = t + t ** 3 / 3, t ** 4 / 12
    return (tr - math.sqrt(tr * tr - 4 * det)) / 2


for t in (0.6, 1.0, 2.5, 4.0):
    s = np.linspace(0, t, 2001)
    rows = np.stack([np.ones_like(s), s], axis=1)
    quad = np.trapezoid(rows[:, :, None] * rows[:, None, :], s, axis=0)
    assert np.abs(quad - gram(t)).max() < 1e-5 * max(1, t ** 3)
    assert abs(lam_min(t) - np.linalg.eigvalsh(gram(t))[0]) < 1e-12
assert abs(lam_min(1.0) - (4 - math.sqrt(13)) / 6) < 1e-15
B1 = 1 / math.sqrt(lam_min(1.0))
assert abs(B1 - 3.90014) < 1e-5

TS = np.linspace(0.6, 4.0, 200)
PTS = np.column_stack([TS, [1 / math.sqrt(lam_min(t)) for t in TS]])
assert 7.7 < PTS[0, 1] < 7.9 and 1.0 < PTS[-1, 1] < 1.1

ALT = ("A graph with the length T of the record from 0.6 to 4 on the horizontal axis and the bound on the vertical "
       "axis. The curve falls from about 7.8 at T = 0.6 to about 1.1 at T = 4. A dot marks the point T = 1 with the "
       "value 3.9.")


@figure("c24-obsv-error", size=(3.2, 2.2), aspect="auto", alt=ALT)
def error(a):
    a.view(-0.3, 4.6, -0.8, 9.6)
    a.axes(0, 4.1, 0, 8.7, xlabel="T", ylabel="", xticks=[1, 2, 3, 4], yticks=[2, 4, 6, 8], over=0.25)
    a.curve(PTS, color="accent")
    a.helper((1.0, 0.0), (1.0, B1))
    a.point((1.0, B1), label="3.900", pos="above right", color="accent", lcolor="ink")
