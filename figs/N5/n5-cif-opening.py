"""N5, Chapter 4, fig:cif-opening.

Cauchy's formula rebuilds f(z) from the values f(zeta) on the unit circle, with the weight 1/(zeta - z). Panel (a)
shows the circle and the points z = 0, 0.5, 0.8. Panel (b) shows the modulus 1/|e^{it} - z| of the weight for each of
them, as t runs over [-pi, pi]. For z = 0 the weight is 1 at every point; as z moves towards the circle, the weight
grows near t = 0, up to 1/(1 - z), and falls on the far side, down to 1/(1 + z).

The method: the program samples the weights and checks the largest and smallest values.
"""

import cmath
import math

from mhb.figlib import FULL, figure

ZS = (0.0, 0.5, 0.8)
T = [-math.pi + 2 * math.pi * k / 400 for k in range(401)]


def weight(z, t):
    return 1 / abs(cmath.exp(1j * t) - z)


for z in ZS:
    ws = [weight(z, t) for t in T]
    assert abs(max(ws) - 1 / (1 - z)) < 1e-9 and abs(min(ws) - 1 / (1 + z)) < 1e-9
ALT = ("Two panels. On the left, the unit circle with three points on the positive real axis: the centre, the point "
       "one half and the point 0.8. On the right, three graphs over the interval from minus pi to pi: a flat line at "
       "height 1, a low hump with top 2, and a tall narrow peak with top 5, all centred at 0.")


def halo_axes(c, *args, **kw):
    """Draw the axes and put a halo under each tick label, because the curves cross them."""
    n0 = len(c.items)
    c.axes(*args, **kw)
    for it in c.items[n0:]:
        if it["kind"] == "label":
            it["halo"] = True


@figure("n5-cif-opening", size=(FULL, 2.2), panels=2, share=False, ratios=(1, 1.5), alt=ALT)
def opening(a, b):
    a.view(-1.35, 1.45, -1.3, 1.35)
    halo_axes(a, -1.25, 1.25, -1.2, 1.2, xlabel="x", ylabel="y", xticks=[], yticks=[])
    a.circle((0, 0), 1, color="ink", width=0.8)
    for k, z in enumerate(ZS):
        a.point((z, 0), color=f"series{k + 1}")
    a.label((0.5, 0), "0.5", pos="above", size="scriptsize")
    a.label((0.8, 0), "0.8", pos="above", size="scriptsize")
    a.label((1, 0), "1", pos="below right", size="scriptsize")
    a.label((0.72, 0.72), "|\\zeta| = 1", pos="above right", size="scriptsize")
    a.caption = "The points $z$"
    halo_axes(b, -3.3, 3.3, 0, 5.2, xlabel="t", ylabel="", xticks=[-math.pi, 0, math.pi],
           xticklabels=["-\\pi", "0", "\\pi"], yticks=[1, 2, 3, 4, 5], zero="")
    for k, z in enumerate(ZS):
        b.curve([(t, weight(z, t)) for t in T], color=f"series{k + 1}", width=1.0)
    b.label((0.3, 5), "z = 0.8", pos="right", size="scriptsize", color="series3")
    b.label((0.6, 1.9), "z = 0.5", pos="right", size="scriptsize", color="series2")
    b.label((-2.2, 1), "z = 0", pos="above", size="scriptsize", color="series1")
    b.caption = "The weight $1/|\\zeta - z|$ at $\\zeta = e^{it}$"
