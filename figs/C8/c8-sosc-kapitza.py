"""C8, Chapter 4, fig:sosc-kapitza. The trace for the inverted pendulum with d/l = 0.1 and g/l = 1.

With s = W t the equation is phi'' = (1/W^2 - 0.1 cos s) phi, so the coefficient is a(s) = -1/W^2 + 0.1 cos s. The program
asserts the traces 2.206, 2.005, 1.979 and 1.901 at the rates 10, 14, 15 and 20, that the trace falls on [9, 22], and that
it passes 2 at 14.173, a little above sqrt 2/0.1 = 14.142.
"""

import math

import numpy as np
from sosckit import trace

from mhb.figlib import figure, style


def tr(w):
    w = np.asarray(w, float)
    return trace(lambda s: -1 / w**2 + 0.1 * math.cos(s))


DOTS = np.array([10.0, 14.0, 15.0, 20.0])
VAL = tr(DOTS)
assert np.max(np.abs(VAL - [2.206, 2.005, 1.979, 1.901])) < 5e-4
assert np.all(np.abs(VAL[:2]) > 2) and np.all(np.abs(VAL[2:]) < 2)
W = np.linspace(9, 22, 131)
Y = tr(W)
assert np.all(np.diff(Y) < 0) and Y[-1] > 1.85
assert tr(14.1725) > 2 > tr(14.1735)

ALT = ("The trace falls from about 2.3 at the rate 9 to about 1.88 at the rate 22. It crosses the level 2, the upper edge "
       "of a shaded band, just right of a dashed line at 14.142. The dots at 10 and 14 lie above the band, and those at 15 "
       "and 20 lie inside it.")


@figure("c8-sosc-kapitza", size=(4.6, 2.6), aspect="auto", alt=ALT)
def kapitza(c):
    c.view(7.4, 23.6, 1.76, 2.4)
    c.region([(8.6, 1.82), (22.4, 1.82), (22.4, 2), (8.6, 2)], color="accent")
    c.axes(8.6, 22.6, 1.82, 2.33, xlabel=r"\Omega", ylabel=r"\operatorname{tr}M", xticks=(10, 14.142, 20),
           xticklabels=("10", "14.142", "20"), yticks=(1.9, 2, 2.1, 2.2, 2.3), origin=(8.6, 1.82), zero="", over=0.0)
    c.segment((8.6, 2), (22.4, 2), color="ink", width=style.CTRL)
    x = 10 * math.sqrt(2)
    c.segment((x, 1.82), (x, 2.3), color="ink", width=style.CTRL, dash="dashed")
    c.curve(list(zip(W.tolist(), Y.tolist())))
    for p in zip(DOTS.tolist(), VAL.tolist()):
        c.point(p, r=2.2)
    c.text((11.2, 1.91), "stable", pos="center", size="footnotesize")
    c.text((18.6, 2.12), "unstable", pos="center", size="footnotesize")
