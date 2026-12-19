"""N5, Chapter 2, fig:cps-exp-strip.

(a) The strip -pi < Im z <= pi with the rectangle -1 < Re z < 1. (b) Its image under e^z, the plane without 0,
and the image of the rectangle, the ring 0.368 < |w| < 2.718. The real axis goes to the positive real axis, and
the line Im z = pi to the negative real axis.

The method: the program checks the radii of the ring and the images of the real axis and of the top edge.
"""

import cmath
import math

from mhb.figlib import FULL, figure

R0, R1 = math.exp(-1), math.exp(1)
assert (round(R0, 3), round(R1, 3)) == (0.368, 2.718)
for x in (-0.7, 0.0, 0.9):
    assert abs(cmath.exp(complex(x, 0)).imag) < 1e-15 and cmath.exp(complex(x, 0)).real > 0
    w = cmath.exp(complex(x, math.pi))
    assert abs(w.imag) < 1e-15 and w.real < 0
ALT = ("Left: a horizontal strip between the lines at height -pi (dashed, not included) and pi (solid, included), "
       "with a shaded rectangle from -1 to 1. Right: the plane, with a shaded ring between the circles of radii "
       "0.37 and 2.72 about 0, and the negative real axis drawn as the image of the top edge.")


def halo_axes(c, *args, **kw):
    """Draw the axes and put a halo under each tick label, because the curves cross them."""
    n0 = len(c.items)
    c.axes(*args, **kw)
    for it in c.items[n0:]:
        if it["kind"] == "label":
            it["halo"] = True


@figure("n5-cps-exp-strip", size=(FULL, 2.2), panels=2, share=False, aspect="equal", alt=ALT)
def strip(a, b):
    a.view(-2.6, 2.6, -3.6, 3.7)
    halo_axes(a, -2.5, 2.5, -3.5, 3.6, xlabel="x", ylabel="y", xticks=[-1, 1], yticks=[-math.pi, math.pi],
           yticklabels=[r"-\pi", r"\pi"])
    a.region([(-2.4, -math.pi), (2.4, -math.pi), (2.4, math.pi), (-2.4, math.pi)], color="light")
    a.region([(-1, -math.pi), (1, -math.pi), (1, math.pi), (-1, math.pi)], color="accent", edge="accent")
    a.segment((-2.4, -math.pi), (2.4, -math.pi), color="ink", dash="dashed")
    a.segment((-2.4, math.pi), (2.4, math.pi), color="ink")
    a.caption = r"the strip and the rectangle"
    b.view(-3.0, 3.0, -3.0, 3.0)
    halo_axes(b, -2.9, 2.9, -2.9, 2.9, xlabel=r"\operatorname{Re}", ylabel=r"\operatorname{Im}", xticks=[-2, 2],
           yticks=[-2, 2])
    outer = [(R1 * math.cos(2 * math.pi * i / 144), R1 * math.sin(2 * math.pi * i / 144)) for i in range(145)]
    inner = [(R0 * math.cos(-2 * math.pi * i / 144), R0 * math.sin(-2 * math.pi * i / 144)) for i in range(145)]
    b.region(outer + inner, color="accent")
    b.circle((0, 0), R1, color="accent")
    b.circle((0, 0), R0, color="accent")
    b.segment((-2.8, 0), (0, 0), color="ink", width=1.2)
    b.point((0, 0), hollow=True)
    b.caption = r"the ring $e^{-1} < |w| < e$"
