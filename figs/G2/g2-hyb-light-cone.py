"""G2, Chapter 10, fig:hyb-light-cone. The three types of vectors in the plane x2 = 0.

The section of R^3 by the plane x2 = 0, with x1 across and x3 up. The light cone meets it in the lines x3 = x1 and
x3 = -x1, and the two sheets of the hyperboloid meet it in the two branches of x3^2 - x1^2 = 1. The program checks
the type of each drawn vector by the sign of its Lorentz form.
"""

import numpy as np

from mhb.figlib import figure


def form(x, y):
    return x[0] * y[0] - x[1] * y[1]  # (x1, x3) coordinates in the plane x2 = 0


T, L, S = (0.45, 1.75), (1.5, 1.5), (1.9, 0.8)
assert form(T, T) < 0 and form(L, L) == 0 and form(S, S) > 0
E3 = (0.0, 1.0)
assert form(E3, E3) == -1

ALT = ("Axes x1 across and x3 up. Two dashed lines through the origin at 45 degrees form the light cone. A curve "
       "above the origin, the upper branch, passes through (0, 1) and rises toward the dashed lines; its mirror "
       "image lies below. Three arrows leave the origin: a timelike one inside the upper cone, a lightlike one "
       "along a dashed line, and a spacelike one outside the cone.")


def halo_axes(c, *args, **kw):
    """Draw the axes and put a halo under the tick labels 1 and -1, which the hyperbolas cross, and under 0, which
    the light cone crosses."""
    n0 = len(c.items)
    c.axes(*args, **kw)
    for it in c.items[n0:]:
        if it["kind"] == "label" and it["text"].strip("$") in ("0", "1", "-1"):
            it["halo"] = True


@figure("g2-hyb-light-cone", size=(3.4, 2.8), alt=ALT)
def light_cone(c):
    c.region([(0, 0), (2.3, 2.3), (-2.3, 2.3)], color="series1", k=0.88)
    halo_axes(c, -2.4, 2.4, -1.6, 2.5, xlabel="x_1", ylabel="x_3")
    for s in (1, -1):
        c.segment((-1.6 * s, -1.6), (2.3 * s, 2.3), color="muted", width=0.6, dash="dashed")
    xs = np.linspace(-2.2, 2.2, 101)
    c.curve([(x, np.sqrt(1 + x * x)) for x in xs], color="series1", width=1.2)
    xs = np.linspace(-1.2, 1.2, 61)
    c.curve([(x, -np.sqrt(1 + x * x)) for x in xs], color="muted", width=0.8)
    c.arrow((0, 0), T, color="series1")
    c.label((0.3, 2.0), "timelike", pos="above right", math=False, color="series1")
    c.arrow((0, 0), L, color="ink")
    c.label(L, "lightlike", pos="right", math=False, gap=4)
    c.arrow((0, 0), S, color="series2")
    c.label(S, "spacelike", pos="right", math=False, color="series2")
    c.point(E3, r"e_3", pos="above left")
    c.label((-1.55, 2.45), r"\mathbf{H}^2", pos="left", color="series1")
