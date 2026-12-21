"""N4, Chapter 3, fig:exu-nonunique. Many solutions of y' = 3 y^(2/3) through (0, 0).

For a <= 0 <= b the function equal to (t - a)^3 for t < a, 0 on [a, b] and (t - b)^3 for t > b solves the equation.
The program checks the equation for the pieces at sample points, draws the cubic y = t^3 (a = b = 0) in the accent
colour, the shifted cubics for b = 0.4, 0.8 and a = -0.4, -0.8 in ink, and shades the region between the axis and
y = t^3.
"""

import numpy as np

from mhb.figlib import WIDE, figure, style

T1, Y1 = 1.6, 2.6
SHIFTS = (0.4, 0.8)


def piece(t, s):
    return (t - s) ** 3


for s in (0.0,) + SHIFTS + tuple(-x for x in SHIFTS):
    for t in np.linspace(-1.5, 1.5, 61):
        y = piece(t, s)
        assert abs(3 * (t - s) ** 2 - 3 * np.cbrt(y) ** 2) < 1e-9

ALT = ("The cubic y = t^3 through the origin, and a shaded region between it and the t axis. Other solutions run "
       "along the t axis for a while and then leave it along copies of the cubic shifted to the right, upward, or "
       "shifted to the left, downward.")
H_IN = 2.6


@figure("n4-exu-nonunique", size=(WIDE, H_IN), aspect="auto", alt=ALT)
def nonunique(c):
    c.view(-T1 - 0.2, T1 + 0.4, -Y1 - 0.2, Y1 + 0.3)
    tc = float(np.cbrt(Y1))
    ts = np.linspace(-tc, tc, 241)
    c.region([(-tc, 0), (tc, 0)] + [(t, t ** 3) for t in ts[::-1]], color="accent")
    c.axes(-T1, T1, -Y1, Y1, xlabel="t", ylabel="y", xticks=[-1, 1], yticks=[-2, -1, 1, 2], halo=True)
    for s in SHIFTS:
        tr = np.linspace(s, min(T1, s + tc), 120)
        c.curve([(t, piece(t, s)) for t in tr], color="ink", width=style.VECTOR)
        tl = np.linspace(max(-T1, -s - tc), -s, 120)
        c.curve([(t, piece(t, -s)) for t in tl], color="ink", width=style.VECTOR)
    c.segment((-max(SHIFTS), 0), (max(SHIFTS), 0), color="ink", width=style.CURVE)
    c.curve([(t, t ** 3) for t in ts], color="accent", width=style.CURVE)
    c.point((0, 0))
