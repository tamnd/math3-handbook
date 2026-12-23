"""P8, Chapter 5, fig:lsi-dual. The variational formula for laws on two points.

For mu = (1/2, 1/2) and f = (2, 0) the program draws 2p and 2p - D(nu | mu) for nu = (p, 1 - p). It checks the maximum
log((e^2 + 1)/2) = 1.434 and its place p = e^2/(e^2 + 1) = 0.881 on a fine grid.
"""

import math

import numpy as np

from mhb.figlib import WIDE, figure


def xlx(x):
    return x * math.log(x) if x > 0 else 0.0


def value(p):
    return 2 * p - (math.log(2) + xlx(p) + xlx(1 - p))


BEST = math.e**2 / (math.e**2 + 1)
TOP = math.log((math.e**2 + 1) / 2)
GRID = np.linspace(0, 1, 20001)
VALS = np.array([value(p) for p in GRID])
assert math.isclose(BEST, 0.881, abs_tol=5e-4) and math.isclose(TOP, 1.434, abs_tol=5e-4)
assert math.isclose(VALS.max(), TOP, abs_tol=1e-7) and math.isclose(GRID[VALS.argmax()], BEST, abs_tol=1e-3)
CURVE = [(p, value(p)) for p in np.linspace(0, 1, 201)]

ALT = ("Over p from 0 to 1 a dashed line rises from 0 to 2. A solid curve starts below 0, touches the line at p = 1/2, "
       "has its maximum 1.43 at p = 0.88, marked by a dot and a thin vertical line, and ends at 1.31.")


@figure("p8-lsi-dual", size=(WIDE * 0.9, 2.1), aspect="auto", alt=ALT)
def dual(a):
    a.axes(0, 1.05, -0.8, 2.1, xlabel="p", ylabel="", xticks=[0.5, 0.881, 1], xticklabels=["0.5", "0.88", "1"],
           yticks=[1, 2], origin=(0, 0), over=0.03, zero="")
    a.segment((BEST, 0), (BEST, TOP), color="muted", width=0.5)
    a.segment((0, 0), (1, 2), color="ink", width=0.9, dash="dashed")
    a.curve(CURVE, color="accent", width=1.2)
    a.point((BEST, TOP), color="accent", r=1.8)
