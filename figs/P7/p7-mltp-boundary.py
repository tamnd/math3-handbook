"""P7, Chapter 9, fig:mltp-boundary. The plane of (beta, r) for m tests with about m^(1 - beta) effects of the size
sqrt(2 r ln m): the boundary of detection, and the line above which the test on the largest value finds the effects.
"""

import math

import numpy as np

from mhb.figlib import WIDE, figure


def edge(b):
    return b - 0.5 if b <= 0.75 else (1 - math.sqrt(1 - b)) ** 2


def largest(b):
    return (1 - math.sqrt(1 - b)) ** 2


assert abs(edge(0.75) - 0.25) < 1e-12 and abs(largest(0.75) - 0.25) < 1e-12 and abs(edge(1) - 1) < 1e-12
assert abs(largest(0.5) - 0.0858) < 5e-5
GRID = [float(v) for v in np.linspace(0.5, 0.9, 81)] + [1 - 0.1 * (1 - k / 60) ** 2 for k in range(1, 61)]
assert all(largest(b) >= edge(b) - 1e-12 for b in GRID)

ALT = ("A square with beta from 0.5 to 1 and r from 0 to 1. A solid curve is a straight line from (0.5, 0) to (0.75, 0.25) and then bends up "
       "to (1, 1). The region under it is tinted. A dashed curve starts at (0.5, 0.086), stays a little above the straight line, and "
       "joins the solid curve at (0.75, 0.25).")


@figure("p7-mltp-boundary", size=(WIDE, 2.7), aspect="auto", alt=ALT)
def boundary(c):
    c.region([(b, edge(b)) for b in GRID] + [(1, 0)])
    c.axes(0.5, 1, 0, 1, xlabel="\\beta", ylabel="r", xticks=[0.5, 0.75, 1], yticks=[0.25, 0.5, 0.75, 1], origin=(0.5, 0), over=0.0, zero="0")
    c.curve([(b, largest(b)) for b in GRID if b <= 0.7501], color="ink", width=0.9, dash="dashed")
    c.curve([(b, edge(b)) for b in GRID])
    c.helper((0.75, 0), (0.75, 0.25))
    c.point((0.75, 0.25), r=1.6)
    c.text((0.86, 0.15), "no test finds them", size="footnotesize")
    c.text((0.67, 0.62), "the largest value is enough", size="footnotesize")
