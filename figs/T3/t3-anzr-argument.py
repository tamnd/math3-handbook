"""T3, Chapter 6, fig:anzr-argument. The image of the boundary of 0.51 <= sigma <= 1, 1 <= t <= 20 under zeta.

The program adds up the changes of the angle along the boundary. The sum is 0. For 0.4 <= sigma <= 1 it is one turn,
from the zero at the height 14.13."""

import math

import numpy as np

from _anzf import zeta
from mhb.figlib import FULL, figure


def sides(x0, x1, t0, t1, n=6000):
    """The images of the bottom, right, top and left side, in the counterclockwise order of the boundary."""
    k = np.linspace(0, 1, n)
    b = [x0 + (x1 - x0) * k + 1j * t0, x1 + 1j * (t0 + (t1 - t0) * k)]
    return [zeta(p) for p in b + [x1 - (x1 - x0) * k + 1j * t1, x0 + 1j * (t1 - (t1 - t0) * k)]]


def turns(parts):
    w = np.concatenate(parts)
    step = np.angle(w[1:] / w[:-1])
    assert np.abs(step).max() < 0.6
    return step.sum() / (2 * math.pi)


S = sides(0.51, 1, 1, 20)
assert abs(turns(S)) < 1e-9 and abs(turns(sides(0.4, 1, 1, 20)) - 1) < 1e-9
W = np.concatenate(S)
NEAR = np.abs(W).min()
assert 0 < NEAR < 0.01 and -0.5 < W.real.min() and W.real.max() < 2.4 and np.abs(W.imag).max() < 1.3
assert 0.3 < S[1].real.min() and S[1].real.max() < 1.9
ALT = ("A closed curve in the plane with several loops, almost all of it to the right of the vertical axis. The solid "
       "part, the image of the left side of the rectangle, makes the large loops. It starts and ends each loop near the "
       "point 0, which a cross marks. The dashed part, from the right side, stays between the real parts 0.3 and 1.9. Two "
       "short dotted arcs join the two parts. The curve does not go around the cross.")


@figure("t3-anzr-argument", size=(FULL * 0.75, 3.0), aspect="equal", alt=ALT)
def argument(c):
    c.axes(-0.4, 2.5, -1.4, 1.4, xlabel="", ylabel="", xticks=[1, 2], yticks=[-1, 1], over=0.15, zero="")
    for w, dash in zip(S, ("dotted", "dashed", "dotted", "solid"), strict=True):
        c.curve([(z.real, z.imag) for z in w[::15]] + [(w[-1].real, w[-1].imag)], color="accent", dash=dash,
                width=1.4 if dash == "dotted" else 1.0)
    for d in (-1, 1):
        c.segment((-0.05, -d * 0.05), (0.05, d * 0.05), color="ink", width=1.3)
    c.label((0, 0), "0", pos="below left", size="footnotesize", gap=4)
