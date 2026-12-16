"""N5, Chapter 2, fig:cps-log-branch.

The argument of e^{it} for 0 <= t <= 2 pi. Followed continuously it is t and gains 2 pi = 6.283 after one turn.
The principal argument Arg e^{it} agrees with it up to t = pi and then jumps down by 2 pi.

The method: the program checks that Arg e^{it} = t for t <= pi and t - 2 pi after, and the gain 2 pi.
"""

import cmath
import math

from mhb.figlib import WIDE, figure

TS = [2 * math.pi * i / 400 for i in range(401)]
for t in TS:
    a = cmath.phase(cmath.exp(1j * t))
    want = t if t <= math.pi + 1e-12 else t - 2 * math.pi
    if abs(t - math.pi) > 1e-9:
        assert abs(a - want) < 1e-9
assert round(TS[-1] - TS[0], 3) == 6.283
ALT = ("A graph over t from 0 to 2 pi. A straight line rises from 0 to 2 pi. A second graph follows it up to t = pi, "
       "where it reaches pi, then jumps down to -pi and rises again to 0 at t = 2 pi.")


@figure("n5-cps-log-branch", size=(WIDE, 2.0), aspect="auto", alt=ALT)
def branch(a):
    a.view(-0.6, 7.0, -3.9, 7.0)
    a.axes(0, 6.8, -3.6, 6.8, xlabel="t", ylabel="", xticks=[math.pi, 2 * math.pi],
           xticklabels=[r"\pi", r"2\pi"], yticks=[-math.pi, math.pi, 2 * math.pi],
           yticklabels=[r"-\pi", r"\pi", r"2\pi"])
    a.curve([(0, 0), (2 * math.pi, 2 * math.pi)], color="ink", width=0.9)
    a.curve([(0, 0.0), (math.pi, math.pi)], color="series1", width=0.9, dash="dashed")
    a.curve([(math.pi, -math.pi), (2 * math.pi, 0)], color="series1", width=0.9, dash="dashed")
    a.point((math.pi, math.pi), color="series1")
    a.point((math.pi, -math.pi), color="series1", hollow=True)
    a.label((5.2, 5.2), "t", pos="above left")
    a.label((5.0, -1.2), r"\operatorname{Arg} e^{it}", pos="below right", color="series1")
