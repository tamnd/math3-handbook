"""C1, Chapter 12, fig:stf-barrier-proof. The change of variable in the proof of the second Dahlquist barrier: zeta =
(w + 1) / (w - 1), or w = (zeta + 1) / (zeta - 1). (a) The zeta plane with the unit circle and the circles |zeta| =
1.5, 2 and 3; the outside of the unit disc is shaded. (b) Their images in the w plane: the unit circle goes to the
imaginary axis and the outside of the disc to the right half plane Re w > 0; the circle |zeta| = r goes to the circle
with centre (r^2 + 1) / (r^2 - 1) and radius 2r / (r^2 - 1). Five points A to E (zeta = -1, i, -i, 2, -2) are marked
in both panels. The program checks the images of the circles to 1e-12, that Re w = 0 on the unit circle, that Re w > 0
at 1000 random points with |zeta| > 1, and that zeta -> 1 is sent far out (|w| > 10^3 at zeta = 1.001)."""

import cmath
import math

import numpy as np

from mhb.figlib import WIDE, figure


def w_of(z):
    return (z + 1) / (z - 1)


RS = [1.5, 2.0, 3.0]
TH = np.linspace(0, 2 * math.pi, 721)
CIRC = {r: r * np.exp(1j * TH) for r in [1.0] + RS}
IMG = {r: w_of(CIRC[r]) for r in RS}
for r in RS:
    c, rad = (r * r + 1) / (r * r - 1), 2 * r / (r * r - 1)
    assert np.abs(np.abs(IMG[r] - c) - rad).max() < 1e-12
th = TH[5:-5]
assert np.abs(w_of(np.exp(1j * th)).real).max() < 1e-12
rng = np.random.default_rng(3)
zs = (1 + rng.exponential(1, 1000)) * np.exp(2j * math.pi * rng.random(1000))
assert w_of(zs).real.min() > 0 and abs(w_of(1.001)) > 1e3
PTS = [("A", -1), ("B", 1j), ("C", -1j), ("D", 2), ("E", -2)]

ALT = ("Two panels. Panel (a), the zeta plane from -3.3 to 3.3 with no tick marks: the unit circle in accent "
       "colour, three grey circles of radius 1.5, 2 and 3 about 0, and the outside of the unit circle shaded. "
       "Points A at -1, B at i, C at -i, D at 2 and E at -2. Panel (b), the w plane: the imaginary axis drawn in "
       "accent colour, the right half plane shaded, and three grey circles inside it: the image of radius 3 is a "
       "small circle about 1.25, the image of radius 2 a circle about 1.67 of radius 1.33, and the image of radius "
       "1.5 a larger circle about 2.6 of radius 2.4. All three pass around the point 1, the image of infinity. A is "
       "at 0, B at -i, C at i, D at 3 and E at 1/3.")


def halo_axes(c, *args, **kw):
    """Draw the axes and put a halo under each tick label, because the curves cross them."""
    n0 = len(c.items)
    c.axes(*args, **kw)
    for it in c.items[n0:]:
        if it["kind"] == "label":
            it["halo"] = True


@figure("c1-stf-barrier-proof", size=(WIDE, 2.3), panels=2, aspect="equal", share=False, alt=ALT)
def plot(a, b):
    halo_axes(a, -3.3, 3.3, -3.3, 3.3, xlabel="\\operatorname{Re} \\zeta", ylabel="\\operatorname{Im} \\zeta",
              xticks=[], yticks=[], over=0.2, zero="")
    a.region([(-3.3, -3.3), (3.3, -3.3), (3.3, 3.3), (-3.3, 3.3)], color="accent", k=0.88)
    a.path([(z.real, z.imag) for z in CIRC[1.0]], color=None, closed=True, fill="white", layer=1)
    a.path([(-3.3, 0), (3.3, 0)], color="ink", width=0.4)
    a.path([(0, -3.3), (0, 3.3)], color="ink", width=0.4)
    a.path([(z.real, z.imag) for z in CIRC[1.0]], color="accent", width=1.1, closed=True)
    for r in RS:
        a.path([(z.real, z.imag) for z in CIRC[r]], color="muted", width=0.6, closed=True)
    a.caption = "$\\zeta$ plane"
    halo_axes(b, -1.2, 5.4, -3.3, 3.3, xlabel="\\operatorname{Re} w", ylabel="\\operatorname{Im} w", xticks=[2, 4],
              yticks=[-2, 2], over=0.2, zero="")
    b.region([(0, -3.3), (5.4, -3.3), (5.4, 3.3), (0, 3.3)], color="accent", k=0.88)
    b.path([(0, 0), (5.4, 0)], color="ink", width=0.4)
    b.path([(0, -3.3), (0, 3.3)], color="accent", width=1.1)
    for r in RS:
        b.path([(w.real, w.imag) for w in IMG[r]], color="muted", width=0.6, closed=True)
    b.point((1, 0), r=1.2, color="muted")
    b.label((1, 0), "\\infty", pos="above", size="footnotesize", color="muted", gap=2)
    for name, z in PTS:
        w = w_of(complex(z))
        for c, p in ((a, complex(z)), (b, w)):
            c.point((p.real, p.imag), r=1.3)
            pos = "above right" if (c is b and name == "E") else "above left"
            # In the w plane, E = 1/3 lies on the image of the circle of radius 2.
            c.label((p.real, p.imag), f"\\text{{{name}}}", pos=pos, size="footnotesize", gap=1.5,
                    halo=c is b and name == "E")
    b.caption = "$w$ plane"
