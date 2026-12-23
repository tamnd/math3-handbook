"""G12, Chapter 12, fig:mahl-siegel.

Left: the Siegel set for n = 2 as the strip |x| <= 1/2, y >= sqrt(3)/2, with the modular domain. Right: the images of the
points of the strip below the arc under tau -> -1/tau, inside the modular domain.

The program checks that the images are in the domain, and compares the areas 1.1547 and 1.0472.
"""

import math

from mhb.figlib import FULL, figure, tint

H = math.sqrt(3) / 2
XS = [-0.5 + i / 80 for i in range(81)]
ARC = [(x, math.sqrt(1 - x * x)) for x in XS]
LOW = [(x, H) for x in XS]
CAP = ARC + LOW[::-1]


def flip(p):
    z = -1 / complex(*p)
    return z.real, z.imag


for i in range(1, 80):
    for j in range(20):
        x = XS[i]
        y = H + (math.sqrt(1 - x * x) - H) * j / 20
        u, v = flip((x, y))
        assert abs(u) <= 0.5 + 1e-12 and u * u + v * v >= 1
STRIP, DOMAIN = 1 / H, math.pi / 3
assert abs(STRIP - 1.1547) < 5e-5 and abs(DOMAIN - 1.0472) < 5e-5
assert abs((STRIP - DOMAIN) / DOMAIN - 0.1027) < 5e-5
TOP = 1.9
ALT = ("Two pictures of a strip in the upper half-plane. On the left the strip starts at a horizontal line, and two light "
       "pieces of it lie below the unit circle. On the right the two images of these pieces lie above the circle.")


@figure("g12-mahl-siegel", size=(0.9 * FULL, 2.35), panels=2, alt=ALT)
def picture(l, r):
    circle = [(math.cos(a), math.sin(a)) for a in [math.radians(30 + 1.5 * i) for i in range(81)]]
    for c in (l, r):
        c.polygon([(0.5, TOP)] + ARC[::-1] + [(-0.5, TOP)], fill=tint("accent", 0.6), color="accent", width=0.0, layer=1)
        c.path(circle, color="muted", width=0.7, dash="dashed", layer=2)
        c.path([(-1.05, 0.5), (1.05, 0.5)], color="light", width=0.0, layer=0)
        for s in (-0.5, 0.5):
            c.path([(s, H), (s, TOP)], color="ink", width=1.2, layer=3)
    l.polygon(CAP, fill=tint("accent", 0.9), color="accent", width=0.0, layer=1)
    l.path([(-0.5, H), (0.5, H)], color="ink", width=1.2, layer=3)
    l.label((0.5, H), r"y = \frac{\sqrt3}{2}", pos="below right", gap=4, box=(1.2, 0.6))
    l.label((0, 1.45), r"\mathcal{F}", pos="center")
    r.path(ARC, color="ink", width=1.2, layer=3)
    im = [flip(p) for p in CAP]
    r.polygon(im, fill=tint("accent", 0.9), color="ink", width=0.8, layer=2)
    r.label((0, 1.45), r"\mathcal{F}", pos="center")
    l.caption, r.caption = "the Siegel set", "the parts that are counted twice"
