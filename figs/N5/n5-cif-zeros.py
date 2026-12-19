"""N5, Chapter 4, fig:cif-zeros.

The zeros of sin(1/z) on C minus {0} are the points 1/(k pi), k a nonzero integer. They gather at 0, which is not in
the region, so the identity theorem does not force sin(1/z) to vanish. Panel (a): the zeros for |k| <= 12 in the
plane, with 0 as a hole. Panel (b): the graph of sin(1/x) on [0.03, 0.4], which crosses 0 at the points 1/(k pi).

The method: the program checks that sin(1/z) vanishes at the marked points.
"""

import cmath
import math

from mhb.figlib import FULL, figure

ZEROS = [1 / (k * math.pi) for k in range(-12, 13) if k != 0]
assert all(abs(cmath.sin(1 / z)) < 1e-12 for z in ZEROS)
XS = [0.03 + k * 0.37 / 2000 for k in range(2001)]
ALT = ("Two panels. On the left, the real axis near 0 with a hollow point at 0 and many dots on both sides that "
       "crowd towards 0, the outermost at plus and minus 1 over pi. On the right, the graph of sine of 1 over x, "
       "which oscillates faster and faster as x falls towards 0.")


def halo_axes(c, *args, **kw):
    """Draw the axes and put a halo under each tick label, because the curves cross them."""
    n0 = len(c.items)
    c.axes(*args, **kw)
    for it in c.items[n0:]:
        if it["kind"] == "label":
            it["halo"] = True


@figure("n5-cif-zeros", size=(FULL, 1.9), panels=2, share=False, ratios=(1, 1.3), aspect="auto", alt=ALT)
def zeros(a, b):
    a.view(-0.44, 0.48, -0.2, 0.22)
    halo_axes(a, -0.4, 0.41, -0.18, 0.18, xlabel="x", ylabel="y", xticks=[-1 / math.pi, 1 / math.pi],
           xticklabels=["-1/\\pi", "1/\\pi"], yticks=[], zero="", over=0.03)
    for z in ZEROS:
        a.point((z, 0), color="accent", r=1.2)
    a.point((0, 0), hollow=True, r=2.0)
    a.label((0, 0.02), "0", pos="above left", size="scriptsize")
    a.caption = "The zeros $1/(k\\pi)$"
    b.view(-0.02, 0.46, -1.3, 1.35)
    halo_axes(b, 0, 0.42, -1.15, 1.15, xlabel="x", ylabel="", xticks=[0.1, 0.2, 0.3, 0.4], yticks=[-1, 1], over=0.02)
    b.curve([(x, math.sin(1 / x)) for x in XS], color="accent", width=0.7)
    b.caption = "The graph of $\\sin(1/x)$"
