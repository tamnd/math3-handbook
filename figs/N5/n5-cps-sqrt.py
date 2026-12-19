"""N5, Chapter 2, fig:cps-sqrt.

(a) The slit plane with the circles |z| = 1, 2, 3, 4 and the rays at the angles k pi/4, k = -3, ..., 3. (b) Their
images under the principal square root: half circles of radii 1, 1.414, 1.732, 2 and rays at the angles k pi/8.

The method: the program checks the radii and the angles with cmath.sqrt, which is the principal square root.
"""

import cmath
import math

from mhb.figlib import FULL, figure

RS = (1, 2, 3, 4)
KS = range(-3, 4)
assert [round(math.sqrt(r), 3) for r in RS] == [1.0, 1.414, 1.732, 2.0]
for r in RS:
    for k in KS:
        w = cmath.sqrt(cmath.rect(r, k * math.pi / 4))
        assert abs(abs(w) - math.sqrt(r)) < 1e-12 and abs(cmath.phase(w) - k * math.pi / 8) < 1e-12
assert abs(cmath.sqrt(complex(-4, 1e-12)) - 2j) < 1e-9 and abs(cmath.sqrt(complex(-4, -1e-12)) + 2j) < 1e-9
TT = [-math.pi + 2 * math.pi * i / 360 for i in range(1, 360)]
COL_C, COL_R = "series1", "series2"
ALT = ("Left: the plane with the negative real axis removed, drawn thick, and a polar grid of four circles and seven "
       "rays. Right: the right half plane with four half circles of radii 1 to 2 and seven rays at multiples of 22.5 "
       "degrees; the imaginary axis is drawn thick as the image of the two sides of the cut.")


def halo_axes(c, *args, **kw):
    """Draw the axes and put a halo under each tick label, because the curves cross them."""
    n0 = len(c.items)
    c.axes(*args, **kw)
    for it in c.items[n0:]:
        if it["kind"] == "label":
            it["halo"] = True


@figure("n5-cps-sqrt", size=(FULL, 2.2), panels=2, share=False, aspect="equal", alt=ALT)
def sqrt(a, b):
    a.view(-4.4, 5.6, -4.4, 4.4)
    halo_axes(a, -4.3, 5.2, -4.3, 4.3, xlabel=r"\operatorname{Re}", ylabel=r"\operatorname{Im}", xticks=[2, 4],
           yticks=[-2, 2])
    for r in RS:
        a.curve([(r * math.cos(t), r * math.sin(t)) for t in TT], color=COL_C, width=0.6)
    for k in KS:
        t = k * math.pi / 4
        a.segment((0, 0), (4 * math.cos(t), 4 * math.sin(t)), color=COL_R, width=0.6)
    a.segment((-4.2, 0), (0, 0), color="ink", width=1.6)
    a.caption = r"the slit plane"
    b.view(-0.6, 2.4, -2.2, 2.2)
    halo_axes(b, -0.4, 2.3, -2.15, 2.15, xlabel=r"\operatorname{Re}", ylabel=r"\operatorname{Im}", xticks=[1, 2],
           yticks=[-1, 1])
    for r in RS:
        s = math.sqrt(r)
        b.curve([(s * math.cos(t / 2), s * math.sin(t / 2)) for t in TT], color=COL_C, width=0.6)
    for k in KS:
        t = k * math.pi / 8
        b.segment((0, 0), (2 * math.cos(t), 2 * math.sin(t)), color=COL_R, width=0.6)
    b.segment((0, -2.05), (0, 2.05), color="ink", width=1.6)
    b.caption = r"the image under $\sqrt{z}$"
