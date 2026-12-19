"""N3, Chapter 9, fig:baire-class-one.

The continuous functions f_n(x) = (2/pi) arctan(n x) on [-1, 1] for n = 1, 4, 16 and 64, and their pointwise limit:
the function that is -1 for x < 0, 0 at 0 and 1 for x > 0. The limit is continuous at every point except 0.

The method: the program checks that f_64 is within 0.01 of the limit for |x| >= 1 and that f_n(0) = 0 for all n.
"""

import math

from mhb.figlib import FULL, figure, style

NS = (1, 4, 16, 64)


def f(n, x):
    return 2 / math.pi * math.atan(n * x)


XS = [-1 + i / 400 for i in range(801)]
assert all(abs(f(64, x) - math.copysign(1, x)) < 0.01 for x in (1.0, -1.0))
assert all(f(n, 0) == 0 for n in NS)
ALT = ("Axes with x from -1 to 1 and y from -1 to 1. Four S-shaped curves through the origin, each steeper than "
       "the last. A thick step graph at height -1 for negative x and at height 1 for positive x, with open dots "
       "at the ends of the two steps and a filled dot at the origin.")


def halo_axes(c, *args, **kw):
    """Draw the axes and put a halo under each tick label, because the curves cross them."""
    n0 = len(c.items)
    c.axes(*args, **kw)
    for it in c.items[n0:]:
        if it["kind"] == "label":
            it["halo"] = True


@figure("n3-baire-class-one", size=(FULL * 0.6, 2.2), aspect="auto", alt=ALT)
def class_one(c):
    halo_axes(c, -1.05, 1.05, -1.15, 1.15, xlabel="x", ylabel="y", xticks=[-1, 1], yticks=[1])
    for i, n in enumerate(NS):
        c.curve([(x, f(n, x)) for x in XS], color=f"series{i + 1}", width=0.9)
    c.label((0.75, f(1, 0.75)), "f_1", pos="below right", size="footnotesize", color="series1")
    c.label((-0.05, 0.8), "f_{64}", pos="left", size="footnotesize", color="series4")
    c.segment((-1, -1), (0, -1), color="ink", width=style.CURVE)
    c.segment((0, 1), (1, 1), color="ink", width=style.CURVE)
    c.point((0, -1), hollow=True, color="ink", r=1.4)
    c.point((0, 1), hollow=True, color="ink", r=1.4)
    c.point((0, 0), color="ink", r=1.4)
    c.label((0, -1), "-1", pos="right", size="footnotesize")
