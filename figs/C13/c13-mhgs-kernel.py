"""C13, Chapter 7, fig:mhgs-kernel. One step of the Metropolis chain for pi = N(0, 1) with the proposal N(x, 1) from
x = 1: the proposal density q(1, .), dashed, the accepted part alpha(1, .) q(1, .), solid, and the rejection
probability r(1) as a bar at y = 1. Checked: alpha q <= q everywhere on the grid, with equality exactly on [-1, 1];
r(1) = 1 - integral of alpha q, by the trapezoid rule on [-9, 11], equals 0.2897 to 5e-5, the value of the Go
program; the mass of alpha q plus r(1) is 1."""
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from mhb.figlib import WIDE, figure, style  # noqa: E402

import math  # noqa: E402

import numpy as np  # noqa: E402

X = 1.0


def q(y):
    return np.exp(-(y - X) ** 2 / 2) / math.sqrt(2 * math.pi)


def aq(y):
    return q(y) * np.minimum(1.0, np.exp(-(y * y - X * X) / 2))


Y = np.linspace(-9, 11, 200001)
assert np.all(aq(Y) <= q(Y) + 1e-15)
EQ = np.isclose(aq(Y), q(Y), rtol=1e-12, atol=0)
assert np.all(EQ[np.abs(Y) <= 1]) and not np.any(EQ[np.abs(Y) > 1 + 1e-4])
R1 = 1 - np.trapezoid(aq(Y), Y)
assert abs(R1 - 0.2897) < 5e-5
assert abs(np.trapezoid(aq(Y), Y) + R1 - 1) < 1e-12

YS = np.linspace(-3, 4, 351)
ALT = ("A dashed bell curve centred at 1 with height 0.40, on an axis from minus 3 to 4. A solid curve lies on the "
       "dashed one between minus 1 and 1 and below it elsewhere; on the right of 1 it falls fast, to about 0.19 at "
       f"1.5. A vertical bar at 1 rises to {R1:.2f} and ends in a dot; it is the rejection probability.")


@figure("c13-mhgs-kernel", size=(WIDE, 2.3), aspect="auto", alt=ALT)
def draw(c):
    c.axes(-3, 4, 0, 0.45, xlabel="y", ylabel="", xticks=[-3, -2, -1, 0, 1, 2, 3, 4], yticks=[0, 0.2, 0.4],
           origin=(-3, 0), over=0.2)
    c.curve(np.c_[YS, q(YS)], color="muted", width=style.VECTOR, dash="dashed")
    c.curve(np.c_[YS, aq(YS)], color="series1", width=style.VECTOR)
    c.segment((X, 0), (X, R1), color="series2", width=2.2)
    c.point((X, R1), color="series2", r=1.8)
    c.label((X + 0.08, 0.1), "r(1)", pos="right", size="footnotesize")
    c.label((-2.9, 0.34), r"\text{dashed: } q(1, y)", pos="right", size="footnotesize")
    c.label((-2.9, 0.27), r"\text{solid: } \alpha(1, y) \, q(1, y)", pos="right", size="footnotesize")
