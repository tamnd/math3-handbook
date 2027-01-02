"""C13, Chapter 7, fig:mhgs-scaling. The speed h(l) = l^2 a(l) of random walk Metropolis in high dimension against
the limit acceptance rate a(l) = 2 Phi(-l/2), for the step l/sqrt(d) and the steps l from 0.01 to 8. The dot marks
the maximum of h, and the dotted line marks its acceptance rate. No random numbers. Checked: the maximum on a grid
of 8000 steps lies at l = 2.381 to three decimals, with a(l) = 0.234 and h(l) = 1.326 to three decimals, and h falls
on both sides of it."""
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from mhb.figlib import WIDE, figure, style  # noqa: E402

import math  # noqa: E402

import numpy as np  # noqa: E402


def acc(l):
    return math.erfc(l / (2 * math.sqrt(2)))


def speed(l):
    return l * l * acc(l)


L = np.linspace(0.001, 8, 8000)
A = np.array([acc(x) for x in L])
H = np.array([speed(x) for x in L])
K = int(np.argmax(H))
LH, AH, HH = L[K], A[K], H[K]
assert abs(LH - 2.381) < 0.0015, LH
assert abs(AH - 0.234) < 0.0005, AH
assert abs(HH - 1.326) < 0.0005, HH
assert np.all(np.diff(H[: K + 1]) > 0) and np.all(np.diff(H[K:]) < 0)

ALT = ("A single hump-shaped curve: the speed of the chain on the vertical axis against the acceptance rate on the "
       "horizontal axis from 0 to 1. The speed is near 0 when almost nothing is accepted and again when almost "
       f"everything is accepted. A dot marks the top of the hump, at the acceptance rate {AH:.3f} and the speed "
       f"{HH:.2f}, and a dotted vertical line runs from it down to the axis.")


@figure("c13-mhgs-scaling", size=(WIDE, 2.4), aspect="auto", alt=ALT)
def draw(cv):
    cv.axes(0, 1, 0, 1.4, xlabel="a", ylabel="h", xticks=[0, 0.234, 0.5, 1], yticks=[0, 0.5, 1],
            origin=(0, 0))
    cv.curve(np.c_[A, H], color="series1", width=style.CURVE)
    cv.segment((AH, 0), (AH, HH), color="muted", width=style.CTRL, dash="dotted")
    cv.point((AH, HH), r=1.6, color="series1")
