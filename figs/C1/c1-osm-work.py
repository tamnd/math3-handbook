"""C1, Chapter 10, fig:osm-work. The error after one period against the number of evaluations of f, for the Kepler
problem q'' = -q / |q|^3 with eccentricity 0.8: q(0) = (0.2, 0), q'(0) = (0, 3), period 2 pi. Euler's method and the
classical Runge-Kutta method run with fixed steps (n = 2^10, ..., 2^20 and n = 2^7, ..., 2^15); the Dormand-Prince
pair runs with tol = 10^-3, ..., 10^-12. The error is the max norm of y(2 pi) - y(0). The program checks that Euler's
method has an error above 0.1 even with 2^20 evaluations, that RK4 needs more than 10,000 evaluations for an error
below 10^-5, and that Dormand-Prince reaches 10^-5 with fewer than 1,000."""

import math

import numpy as np

from _c1 import logaxes
from _osm import dopri, euler, rk4
from mhb.figlib import WIDE, figure

E = 0.8
Y0 = np.array([1 - E, 0.0, 0.0, math.sqrt((1 + E) / (1 - E))])
T = 2 * math.pi


def kepler(t, y):
    r3 = (y[0] * y[0] + y[1] * y[1]) ** 1.5
    return np.array([y[2], y[3], -y[0] / r3, -y[1] / r3])


def fixed(step, n):
    h, y = T / n, Y0.copy()
    for i in range(n):
        y = step(kepler, i * h, y, h)
    return float(np.max(np.abs(y - Y0)))


EULER = [(2 ** k, fixed(euler, 2 ** k)) for k in range(10, 21, 2)]
RK4 = [(4 * 2 ** k, fixed(rk4, 2 ** k)) for k in range(7, 16)]
DP = []
for k in range(3, 13):
    _, ys, ev, _ = dopri(kepler, 0, T, Y0, 10.0 ** -k, 1e-3)
    DP.append((ev, float(np.max(np.abs(ys[-1] - Y0)))))
assert EULER[-1][1] > 0.1, EULER[-1]
assert min(n for n, e in RK4 if e < 1e-5) > 10000 and min(n for n, e in DP if e < 1e-5) < 1000, (RK4, DP)

ALT = ("A plot of the error after one orbit against the number of evaluations of f, both on scales of powers of ten, "
       "evaluations from 100 to 2 x 10^6 and error from 10^-10 to 10. Euler's method falls slowly and stays high: its "
       "error is still 0.15 after a million evaluations. The classical Runge-Kutta method falls steeply with slope -4 "
       "from 1.8 at 512 evaluations to 3.5 x 10^-10 at 130,000. The Dormand-Prince pair lies left of it: it reaches "
       "the same errors with about ten times fewer evaluations, down to 1.5 x 10^-9 at 3,500 evaluations.")


@figure("c1-osm-work", size=(WIDE, 2.4), aspect="auto", alt=ALT)
def plot(c):
    logaxes(c, 2, 6.5, -10, 1, xlabel="\\text{evaluations}", ylabel="\\text{error}", xticks=[2, 3, 4, 5, 6],
            yticks=[-10, -8, -6, -4, -2, 0], over=0.1)
    for i, (data, lab, pos) in enumerate(((EULER, "\\text{Euler}", "above"), (RK4, "\\text{RK4}", "right"),
                                          (DP, "\\text{Dormand-Prince}", "below left"))):
        col = f"series{i + 1}"
        pts = [(math.log10(n), math.log10(e)) for n, e in data]
        c.polyline(pts, color=col, width=1.0)
        for p in pts:
            c.point(p, r=1.1, color=col)
        anchor = pts[len(pts) // 2] if i == 0 else pts[-2] if i == 1 else pts[7]
        c.label(anchor, lab, pos=pos, size="footnotesize", color=col, gap=4)
