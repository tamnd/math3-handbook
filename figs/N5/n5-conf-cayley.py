"""N5, Chapter 9, fig:conf-cayley.

The lines Re z = k/2, -4 <= k <= 4, and Im z = 0.25, 0.5, 1, 2 in the upper half plane, and their images under the
Cayley transform C(z) = (z - i)/(z + i). The line Im z = t goes to the circle with centre t/(1 + t) and radius
1/(1 + t), which touches the unit circle at 1, and C(i) = 0.

The method: the program maps points of each horizontal line and checks that they lie on the stated circle, checks
C(i) = 0, and checks that the images of the vertical lines stay in the unit disc and tend to 1.
"""

import math

from mhb.figlib import FULL, figure


def C(z):
    return (z - 1j) / (z + 1j)


TS = (0.25, 0.5, 1, 2)
XS = [k / 2 for k in range(-4, 5)]
assert abs(C(1j)) < 1e-15
for t in TS:
    for k in range(-50, 51):
        w = C(math.tan(k * math.pi / 102) + 1j * t)
        assert abs(abs(w - t / (1 + t)) - 1 / (1 + t)) < 1e-12
YS = [0.0] + [math.exp(-3 + 9 * j / 200) for j in range(201)]
for x in XS:
    ws = [C(x + 1j * y) for y in YS]
    assert all(abs(w) <= 1 + 1e-12 for w in ws) and abs(ws[-1] - 1) < 0.01

ALT = ("Left: the upper half plane with a grid of vertical and horizontal lines. Right: the unit disc with the image "
       "grid, where the horizontal lines become circles that touch the unit circle at 1 and the vertical lines become "
       "arcs from the unit circle to the point 1.")


def halo_axes(c, *args, **kw):
    """Draw the axes and put a halo under each tick label, because the curves cross them."""
    n0 = len(c.items)
    c.axes(*args, **kw)
    for it in c.items[n0:]:
        if it["kind"] == "label":
            it["halo"] = True


@figure("n5-conf-cayley", size=(FULL, 1.75), panels=2, share=False, aspect="equal", alt=ALT)
def cayley(a, b):
    a.view(-2.45, 2.55, -0.35, 2.75)
    halo_axes(a, -2.35, 2.35, 0, 2.6, xlabel=r"\operatorname{Re}", ylabel=r"\operatorname{Im}", xticks=[-1, 1],
           yticks=[1, 2], zero="0")
    for x in XS:
        a.segment((x, 0), (x, 2.5), color="ink", width=0.6)
    for t in TS:
        a.segment((-2.25, t), (2.25, t), color="accent", width=0.8)
    a.point((0, 1), label="i", pos="above left")
    a.caption = "lines in $\\mathbb{H}$"
    b.view(-1.25, 1.35, -1.2, 1.25)
    b.circle((0, 0), 1, color="muted", width=1.0)
    for x in XS:
        b.curve([(C(x + 1j * y).real, C(x + 1j * y).imag) for y in YS], color="ink", width=0.6)
    for t in TS:
        b.circle((t / (1 + t), 0), 1 / (1 + t), color="accent", width=0.8)
    b.point((0, 0), label="0", pos="below left")
    b.point((1, 0), label="1", pos="right")
    b.caption = "their images under $C$"
