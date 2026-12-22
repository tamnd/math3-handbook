"""N11, Chapter 12, fig:esy-ellipticity. The form x^2 + y^2 + t x y on the diagonal matrices, for t = 1 and t = 3.

The level lines are drawn in polar form, r^2 (1 + t sin(a) cos(a)) = c. The matrices of rank 1 are the two axes. The
program checks that for t = 3 the form is negative in the shaded sectors and equal to |xi|^2 on the axes.
"""

import math

from mhb.figlib import FULL, figure
from mhb.figlib.tikz import tint

R = 1.6


def form(t, x, y):
    return x * x + y * y + t * x * y


LOW, HIGH = math.atan((-3 + math.sqrt(5)) / 2), math.atan((-3 - math.sqrt(5)) / 2)      # the zeros for t = 3
assert abs(form(3, math.cos(LOW), math.sin(LOW))) < 1e-12 and abs(form(3, math.cos(HIGH), math.sin(HIGH))) < 1e-12
assert form(3, 1, -1) == -1 and form(3, 1, 0) == form(3, 0, 1) == form(1, 1, 0) == 1
assert min(form(1, math.cos(a / 50), math.sin(a / 50)) for a in range(320)) > 0.499


def level(t, c, a0, a1, n=240):
    """The parts of the level line in the square |x|, |y| <= R for the angles from a0 to a1."""
    out, run = [], []
    for i in range(n + 1):
        a = a0 + (a1 - a0) * i / n
        q = (1 + t * math.sin(a) * math.cos(a)) / c
        r = 1 / math.sqrt(q) if q > 1e-9 else 99.0
        p = (r * math.cos(a), r * math.sin(a))
        if max(abs(p[0]), abs(p[1])) <= R:
            run.append(p)
        elif run:
            out.append(run)
            run = []
    return out + ([run] if run else [])


ALT = ("Two planes with thick horizontal and vertical axes, marked rank 1. (a) Ellipses around the origin, longer in the "
       "direction from upper left to lower right. (b) Hyperbolas. Two shaded sectors, at the upper left and the lower "
       "right, are marked as negative. The axes do not meet the sectors except at the origin.")


@figure("n11-esy-ellipticity", size=(FULL * 0.9, 2.7), panels=2, aspect="equal", alt=ALT)
def draw(one, two):
    for c in (one, two):
        c.view(-R - 0.05, R + 0.25, -R - 0.05, R + 0.25)
    far = R / math.tan(-HIGH)
    for s in (1, -1):
        two.polygon([(0, 0), (s * far, -s * R), (s * R, -s * R), (s * R, s * R * math.tan(LOW))],
                    fill=tint("accent", 0.22), color=None, layer=0)
        two.segment((0, 0), (s * far, -s * R), color="accent", width=0.8, dash="dashed")
        two.segment((0, 0), (s * R, s * R * math.tan(LOW)), color="accent", width=0.8, dash="dashed")
        two.label((s * 1.02, -s * 1.02), "< 0", pos="center", color="accent", size="footnotesize")
    for v in (0.15, 0.5, 1, 1.6):
        for run in level(1, v, 0, 2 * math.pi):
            one.path(run, color="muted", width=0.8)
        for k in (0, 1):
            for run in level(3, v, LOW + k * math.pi, HIGH + math.pi + k * math.pi):
                two.path(run, color="muted", width=0.8)
    for v in (-0.15, -0.5):
        for k in (0, 1):
            for run in level(3, v, HIGH + k * math.pi, LOW + k * math.pi):
                two.path(run, color="accent", width=0.8)
    for c in (one, two):
        c.segment((-R, 0), (R, 0), color="ink", width=1.8)
        c.segment((0, -R), (0, R), color="ink", width=1.8)
        c.label((R, 0), "x", pos="right")
        c.label((0, R), "y", pos="above")
