"""N5, Chapter 6, fig:res-trigonometric.

(a) The unit circle and the poles of F(z) = 2/(z^2 + 4z + 1): the pole -2 + sqrt 3 = -0.268 lies inside with the
residue 1/sqrt 3, and the pole -2 - sqrt 3 = -3.732 lies outside. (b) The integrand 1/(2 + cos t) on [0, 2 pi], drawn three times higher,
between 1/3 and 1, with the area 2 pi/sqrt 3 = 3.628.

The method: the program finds the roots, checks which one lies in the disc, computes the residue 2/(2a + 4), and
compares 2 pi times it with the trapezoid sum of the integrand.
"""

import cmath
import math

from mhb.figlib import FULL, figure

A, B = -2 + math.sqrt(3), -2 - math.sqrt(3)
assert abs(A * A + 4 * A + 1) < 1e-12 and abs(B * B + 4 * B + 1) < 1e-12
assert abs(A + 0.268) < 5e-4 and abs(B + 3.732) < 5e-4 and abs(A) < 1 < abs(B)
RES = 2 / (2 * A + 4)
assert abs(RES - 1 / math.sqrt(3)) < 1e-12
AREA = 2 * math.pi * RES
N = 400
trap = sum(1 / (2 + math.cos(2 * math.pi * k / N)) for k in range(N)) * 2 * math.pi / N
assert abs(trap - AREA) < 1e-10 and abs(AREA - 3.628) < 5e-4
g = [1 / (2 + math.cos(2 * math.pi * k / N)) for k in range(N + 1)]
assert abs(min(g) - 1 / 3) < 1e-9 and abs(max(g) - 1) < 1e-12

ALT = ("Two panels. Left: the unit circle in the complex plane, a filled point at -0.268 inside it and a hollow "
       "point at -3.732 outside it. Right: the graph of 1/(2 + cos theta) for theta from 0 to 2 pi, with the area "
       "under it shaded; the graph starts at 1/3, rises to 1 at theta = pi and falls back to 1/3.")


def halo_axes(c, *args, **kw):
    """Draw the axes and put a halo under each tick label, because the curves cross them."""
    n0 = len(c.items)
    c.axes(*args, **kw)
    for it in c.items[n0:]:
        if it["kind"] == "label":
            it["halo"] = True


@figure("n5-res-trigonometric", size=(FULL, 1.8), panels=2, share=False, aspect="equal", alt=ALT)
def trig(a, b):
    a.view(-4.3, 1.6, -1.45, 1.55)
    halo_axes(a, -4.1, 1.3, -1.3, 1.3, xlabel=r"\operatorname{Re}", ylabel=r"\operatorname{Im}", xticks=[-3, -2, -1, 1],
           yticks=[1], zero="")
    a.circle((0, 0), 1, color="accent", width=1.2)
    n0 = len(a.items)
    a.point((A, 0), label=r"-2 + \sqrt3", pos="above left", color="accent")
    for it in a.items[n0:]:
        if it["kind"] == "label":
            it["halo"] = True  # the unit circle runs through the label
    a.point((B, 0), label=r"-2 - \sqrt3", pos="above", hollow=True)
    a.caption = "the poles of $F$"
    b.view(-0.6, 7.1, -0.7, 3.6)
    halo_axes(b, 0, 6.6, 0, 3.2, xlabel=r"\theta", ylabel="", xticks=[math.pi, 2 * math.pi],
           xticklabels=[r"\pi", r"2\pi"], yticks=[1, 3], yticklabels=[r"\frac13", "1"], zero="0")
    pts = [(2 * math.pi * k / N, 3 * g[k]) for k in range(N + 1)]
    b.region([(0, 0)] + pts + [(2 * math.pi, 0)], color="accent", k=0.85)
    b.curve(pts, color="accent")
    b.caption = r"$\frac{1}{2 + \cos \theta}$"
