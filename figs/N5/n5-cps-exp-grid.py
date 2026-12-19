"""N5, Chapter 2, fig:cps-exp-grid.

(a) The lines y = k pi/4 for k = -3, ..., 4 and x = -1, -1/2, 0, 1/2, 1. (b) Their images under e^z: rays at the
angles k pi/4 and circles of radii e^{-1} = 0.368, 0.607, 1, 1.649 and e = 2.718. The lines and their images
meet at right angles.

The method: the program checks the radii, the angles of the rays, and that the images of the two families meet at
right angles, by the derivative e^z applied to the directions 1 and i.
"""

import cmath
import math

from mhb.figlib import FULL, figure

XS = (-1, -0.5, 0, 0.5, 1)
KS = range(-3, 5)
RADII = [math.exp(x) for x in XS]
assert [round(r, 3) for r in RADII] == [0.368, 0.607, 1.0, 1.649, 2.718]
for k in KS:
    w = cmath.exp(complex(0.3, k * math.pi / 4))
    assert abs(cmath.phase(w) - (k * math.pi / 4 if k < 4 else math.pi)) < 1e-12
for x in XS:
    for k in KS:
        d = cmath.exp(complex(x, k * math.pi / 4))
        assert abs((d * 1).real * (d * 1j).real + (d * 1).imag * (d * 1j).imag) < 1e-12
COL_H, COL_V = "series1", "series2"
ALT = ("Left: a grid of eight horizontal lines at multiples of pi/4 and five vertical lines from -1 to 1. Right: "
       "their images under e to the z, eight rays from 0 at multiples of 45 degrees and five circles about 0 with "
       "radii from 0.37 to 2.72.")


def halo_axes(c, *args, **kw):
    """Draw the axes and put a halo under each tick label, because the grid lines cross them."""
    n0 = len(c.items)
    c.axes(*args, **kw)
    for it in c.items[n0:]:
        if it["kind"] == "label":
            it["halo"] = True


@figure("n5-cps-exp-grid", size=(FULL, 2.2), panels=2, share=False, aspect="equal", alt=ALT)
def grid(a, b):
    a.view(-1.6, 1.6, -2.75, 3.55)
    halo_axes(a, -1.4, 1.4, -2.6, 3.45, xlabel="x", ylabel="y", xticks=[-1, 1], yticks=[-math.pi / 2, math.pi / 2, math.pi],
           yticklabels=[r"-\pi/2", r"\pi/2", r"\pi"])
    for k in KS:
        a.segment((-1, k * math.pi / 4), (1, k * math.pi / 4), color=COL_H, width=0.6)
    for x in XS:
        a.segment((x, -3 * math.pi / 4), (x, math.pi), color=COL_V, width=0.6)
    a.caption = r"the grid in the $z$-plane"
    b.view(-3.0, 3.0, -3.0, 3.0)
    halo_axes(b, -2.9, 2.9, -2.9, 2.9, xlabel=r"\operatorname{Re}", ylabel=r"\operatorname{Im}", xticks=[-2, 2],
           yticks=[-2, 2])
    for k in KS:
        t = k * math.pi / 4
        b.segment((RADII[0] * math.cos(t), RADII[0] * math.sin(t)), (RADII[-1] * math.cos(t), RADII[-1] * math.sin(t)),
                  color=COL_H, width=0.6)
    for r in RADII:
        b.circle((0, 0), r, color=COL_V, width=0.6)
    b.caption = r"the images under $e^z$"
