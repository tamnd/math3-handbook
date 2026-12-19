"""N5, Chapter 12, fig:gz-reflection.

The function pi/sin(pi x) on -1.5 < x < 2.5, cut at |y| = 8, as a curve, and the products Gamma(x) Gamma(1 - x) at the
points x = k/10 that are not integers, as dots. The dots lie on the curve; at x = 1/2 both are pi.

The method: the program evaluates math.gamma and checks that the two sides agree to 10^{-12} in relative terms at
every dot, and that Gamma(1/2)^2 = pi.
"""

import math

from mhb.figlib import FULL, figure

DOTS = []
for k in range(-14, 25):
    if k % 10 == 0:
        continue
    x = k / 10
    y = math.gamma(x) * math.gamma(1 - x)
    assert abs(y / (math.pi / math.sin(math.pi * x)) - 1) < 1e-12
    if abs(y) <= 8:
        DOTS.append((x, y))
assert abs(math.gamma(0.5) ** 2 - math.pi) < 1e-14

ALT = ("The graph of pi over sin(pi x) between -1.5 and 2.5, with vertical dashed lines at -1, 0, 1 and 2, made of "
       "U shaped branches that alternate in sign, and dots for the products Gamma(x) Gamma(1 - x) that lie on it.")


def piece(a, b):
    pts = []
    for k in range(301):
        x = a + (b - a) * k / 300
        y = math.pi / math.sin(math.pi * x)
        if abs(y) <= 8:
            pts.append((x, y))
    return pts


def halo_axes(c, *args, **kw):
    """Draw the axes and put a halo under each tick label, because the curves cross them."""
    n0 = len(c.items)
    c.axes(*args, **kw)
    for it in c.items[n0:]:
        if it["kind"] == "label":
            it["halo"] = True


@figure("n5-gz-reflection", size=(FULL * 0.55, 1.7), aspect="auto", alt=ALT)
def reflection(c):
    halo_axes(c, -1.5, 2.5, -8, 8, xlabel="x", ylabel="", xticks=[-1, 1, 2], yticks=[-6, -3, 3, 6])
    for n in (-1, 0, 1, 2):
        c.segment((n, -8), (n, 8), color="muted", dash="dashed")
    for a, b in [(-1.5, -1 - 1e-4), (-1 + 1e-4, -1e-4), (1e-4, 1 - 1e-4), (1 + 1e-4, 2 - 1e-4), (2 + 1e-4, 2.5)]:
        c.curve(piece(a, b), color="accent")
    for p in DOTS:
        c.point(p, r=1.2)
    c.label((0.5, math.pi), r"\pi", pos="above", size="footnotesize")
