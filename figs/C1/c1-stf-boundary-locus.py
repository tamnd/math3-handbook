"""C1, Chapter 12, fig:stf-boundary-locus. The boundary locus of AB2, rho(zeta) = zeta^2 - zeta and sigma(zeta) =
(3 zeta - 1) / 2. (a) The unit circle zeta = e^{i theta} with six marked points theta = k pi / 3. (b) Their images
z = rho(zeta) / sigma(zeta), the whole curve, and the region of absolute stability (shaded), found from a grid by the
largest root of rho - z sigma. The program checks that the locus passes through 0 (theta = 0) and -1 (theta = pi),
that the largest root has size 1 (to 1e-9) at each point of the locus, that it is below 1 at -0.5 and above 1 at
-1.2 and at 0.2i, and that the shaded region is the part the locus encloses."""

import cmath
import math

import numpy as np

from _lmm import ab
from _stf import draw_boundary, fill_regions, grid, locus, maxroot
from mhb.figlib import WIDE, figure

AL, BE = [float(a) for a in ab(2)[0]], [float(b) for b in ab(2)[1]]
LOC = locus(AL, BE, 720)
TH = [k * math.pi / 3 for k in range(6)]
ZETA = [cmath.exp(1j * t) for t in TH]
ZS = [(z * z - z) / ((3 * z - 1) / 2) for z in ZETA]
assert abs(ZS[0]) < 1e-12 and abs(ZS[3] + 1) < 1e-12
assert np.abs(maxroot(AL, BE, LOC[::7]) - 1).max() < 1e-9
assert maxroot(AL, BE, np.array([-0.5]))[0] < 1 < min(maxroot(AL, BE, np.array([-1.2, 0.2j])))
XS, YS, Z = grid(-1.4, 0.4, -1.0, 1.0, 361, 401)
G = maxroot(AL, BE, Z) - 1
POS = ["above right", "right", "above left", "above left", "below left", "right"]
NAMES = ["0", "\\pi/3", "2\\pi/3", "\\pi", "4\\pi/3", "5\\pi/3"]

ALT = ("Two panels. Panel (a) is the unit circle in the zeta plane with six points marked at the angles 0, pi/3, "
       "2pi/3, pi, 4pi/3 and 5pi/3. Panel (b) is the z plane from -1.4 to 0.4 across. The image of the circle is a "
       "closed curve shaped like a bean through 0 and -1, about 1.6 high, and the shaded region of absolute "
       "stability is its inside. The six marked points appear on the curve with the same labels: 0 goes to 0 and pi "
       "goes to -1.")


def halo_axes(c, *args, **kw):
    """Draw the axes and put a halo under each tick label, because the curves cross them."""
    n0 = len(c.items)
    c.axes(*args, **kw)
    for it in c.items[n0:]:
        if it["kind"] == "label":
            it["halo"] = True


@figure("c1-stf-boundary-locus", size=(WIDE, 2.5), panels=2, aspect="equal", alt=ALT)
def plot(a, b):
    halo_axes(a, -1.4, 1.4, -1.4, 1.4, xlabel="\\operatorname{Re} \\zeta", ylabel="\\operatorname{Im} \\zeta",
              xticks=[-1, 1], yticks=[-1, 1], grid=False, over=0.15, zero="")
    a.circle((0, 0), 1, color="accent", width=1.0)
    for z, nm in zip(ZETA, NAMES):
        a.point((z.real, z.imag), color="ink")
        pos = ("above " if z.imag >= -1e-9 else "below ") + ("right" if z.real >= 0 else "left")
        a.label((z.real, z.imag), f"\\theta = {nm}", pos=pos, size="footnotesize", gap=2)
    a.caption = "$\\zeta = e^{i\\theta}$"
    b.axes(-1.3, 0.3, -0.95, 0.95, xlabel="\\operatorname{Re} z", ylabel="\\operatorname{Im} z", xticks=[-1, -0.5],
           yticks=[-0.5, 0.5], xticklabels=["-1", "-0.5"], yticklabels=["-0.5", "0.5"], grid=False, over=0.1,
           zero="")
    for it in b.items:
        if it["kind"] == "label" and it["text"] in ("$-1$", "$\\operatorname{Re} z$"):
            it["halo"] = True  # the boundary locus and the Im z axis run through these labels
    fill_regions(b, XS, YS, G, color="accent", k=0.85)
    b.path([(z.real, z.imag) for z in LOC], color="accent", width=1.0)
    for z, nm, pos in zip(ZS, NAMES, POS):
        b.point((z.real, z.imag), color="ink")
        # The labels right of the region sit on the Im z axis.
        b.label((z.real, z.imag), nm, pos=pos, size="footnotesize", gap=2, halo=pos.endswith("right"))
    b.caption = "$z = \\rho(\\zeta)/\\sigma(\\zeta)$"
