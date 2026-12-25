"""N8, Chapter 10, fig:pont-compact-open. The neighbourhood W([-1, 1], 1/2) of the trivial character of R.

|e^(i a) - 1| < 1/2 means |a| < 2 arcsin(1/4) = 0.5054 for -pi < a <= pi. The angle of e^(2 pi i x xi) is 2 pi x xi reduced
to (-pi, pi]. For xi = 0.06 it is at most 0.3770 on [-1, 1], and for xi = 0.3 it is 1.8850 at x = 1. The neighbourhood is
|xi| < 0.5054/(2 pi) = 0.0804.
"""

import cmath
import math

from mhb.figlib import FULL, figure

PI = math.pi
A = 2 * math.asin(0.25)
assert round(A, 4) == 0.5054 and round(A / (2 * PI), 4) == 0.0804
assert abs(abs(cmath.exp(1j * A) - 1) - 0.5) < 1e-12
NEAR, FAR = 0.06, 0.3
assert 2 * PI * NEAR < A < 2 * PI * FAR
END = 4.5

ALT = ("The graph of angles over the line from -4.5 to 4.5. A shaded box covers x from -1 to 1 and the angles up to "
       "0.5054 in size. A solid line of small slope passes through the origin and crosses the box from its left to "
       "its right side. A steep dashed line leaves the box through the top and bottom and jumps from pi to -pi at "
       "x = -5/3 and x = 5/3.")


def pieces(xi):
    """The graph of the reduced angle on [-END, END], cut at its jumps x = (k + 1/2)/xi."""
    cuts = [(k + 0.5) / xi for k in range(-5, 5) if abs((k + 0.5) / xi) < END]
    ends = [-END, *cuts, END]
    for x0, x1 in zip(ends, ends[1:]):
        k = round((x0 + x1) / 2 * xi)
        yield (x0, 2 * PI * (x0 * xi - k)), (x1, 2 * PI * (x1 * xi - k))


@figure("n8-pont-compact-open", size=(FULL * 0.95, 2.3), aspect="auto", alt=ALT)
def neighbourhood(c):
    c.region([(-1, -A), (1, -A), (1, A), (-1, A)], color="accent", edge="muted", width=0.6)
    c.axes(-END, END, -PI, PI, xlabel="x", ylabel="", xticks=list(range(-4, 5)), yticks=[-PI, -A, 0, A, PI],
           yticklabels=[r"-\pi", "-0.505", "0", "0.505", r"\pi"], over=0.25, origin=(-END, -PI))
    c.construction((-END, 0), (END, 0))
    for p, q in pieces(FAR):
        c.segment(p, q, dash="dashed", width=1.0)
    for p, q in pieces(NEAR):
        c.segment(p, q, color="accent", width=1.3)
    c.label((3.7, 2 * PI * 3.7 * NEAR), r"\xi = 0.06", pos="above", size="footnotesize", color="accent", gap=5)
    c.label((1.35, 2 * PI * 1.35 * FAR), r"\xi = 0.3", pos="right", size="footnotesize", gap=5)
