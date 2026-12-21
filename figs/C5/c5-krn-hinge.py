"""C5, Chapter 11, fig:krn-hinge. Four losses of a point as functions of its margin m = y f(x): the 0-1 loss, which is
1 for m <= 0 and 0 otherwise, the hinge loss max(0, 1 - m), the logistic loss log2(1 + e^(-m)) and the squared loss
(1 - m)^2. The hinge, logistic and squared losses lie on or above the 0-1 loss, and the hinge loss is 0 from
m = 1 on. The program checks these facts on a grid and the values 2, 1.895 and 4 at m = -1."""

import math

import numpy as np

from mhb.figlib import FULL, figure

M = np.linspace(-2, 3, 501)


def zero_one(m):
    return 1.0 if m <= 0 else 0.0


def hinge(m):
    return max(0.0, 1 - m)


def logistic(m):
    return math.log2(1 + math.exp(-m))


def squared(m):
    return (1 - m) ** 2


for m in M:
    for f in (hinge, logistic, squared):
        assert f(m) >= zero_one(m) - 1e-12
    if m >= 1:
        assert hinge(m) == 0
assert (hinge(-1), round(logistic(-1), 3), squared(-1)) == (2, 1.895, 4)
assert round(logistic(0), 12) == 1 and zero_one(0.0) == 1

ALT = ("Four losses over the margin from -2 to 3. The 0-1 loss is a step from 1 down to 0 at margin 0. The hinge "
       "loss is a straight line falling to 0 at margin 1 and flat after it. The logistic loss is a smooth curve "
       "through 1 at margin 0 that tends to 0. The squared loss is a parabola with its lowest point 0 at margin 1, "
       "rising again to the right.")


@figure("c5-krn-hinge", size=(FULL, 2.4), aspect="auto", alt=ALT)
def losses(c):
    c.axes(-2, 3.1, 0, 3.2, xlabel="m", ylabel=r"\text{loss}", xticks=[-1, 0, 1, 2, 3], yticks=[1, 2, 3],
           origin=(-2, 0), zero="", over=0.15)
    c.segment((-2, 1), (0, 1), color="ink", width=1.0)
    c.segment((0, 0), (3, 0), color="ink", width=1.0)
    c.point((0, 1), color="ink", r=1.3)
    c.point((0, 0), color="ink", hollow=True, r=1.3)
    c.curve([(m, hinge(m)) for m in M if hinge(m) <= 3.1], color="series1", width=1.0)
    c.curve([(m, logistic(m)) for m in M if logistic(m) <= 3.1], color="series2", width=1.0, dash="dashed")
    c.curve([(m, squared(m)) for m in M if squared(m) <= 3.1], color="series3", width=1.0, dash="dotted")
    c.label((-1.5, hinge(-1.5)), r"\text{hinge}", pos="above right", color="series1", size="scriptsize")
    c.label((1.8, logistic(1.8)), r"\text{logistic}", pos="above right", color="series2", size="scriptsize")
    c.label((2.7, squared(2.7)), r"\text{squared}", pos="right", color="series3", size="scriptsize")
    c.label((-1.0, 1), r"0\text{-}1", pos="below", color="ink", size="scriptsize")
