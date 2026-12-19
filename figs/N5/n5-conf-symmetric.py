"""N5, Chapter 9, fig:conf-symmetric.

The unit circle, the point z = 0.5 + 0.25i and its symmetric point z* = z/|z|^2 = 1.6 + 0.8i. Three circles through
z and z* and the line through both meet the unit circle at right angles, and a circle with centre m and radius rho
meets the unit circle at right angles exactly when |m|^2 = 1 + rho^2.

The method: the program computes z*, puts the centres of three circles on the perpendicular bisector of z and z*,
and checks |m|^2 = 1 + rho^2 for each, and that the line through z and z* passes through 0.
"""

from mhb.figlib import FULL, figure

Z = 0.5 + 0.25j
ZS = Z / abs(Z) ** 2
assert abs(ZS - (1.6 + 0.8j)) < 1e-12
MID = (Z + ZS) / 2
NORMAL = 1j * (ZS - Z) / abs(ZS - Z)
CIRCLES = []
for t in (-0.6, 0.0, 0.6):
    m = MID + t * NORMAL
    rho = abs(m - Z)
    assert abs(abs(m - ZS) - rho) < 1e-12
    assert abs(abs(m) ** 2 - 1 - rho ** 2) < 1e-12
    CIRCLES.append((m, rho))
assert abs((ZS / Z).imag) < 1e-12 and (ZS / Z).real > 0

ALT = ("The unit circle, a point z inside it and the point z* outside it on the same ray from 0. Three circles pass "
       "through both points, and each crosses the unit circle at right angles, as does the line through 0, z and z*.")


def halo_axes(c, *args, **kw):
    """Draw the axes and put a halo under each tick label, because the curves cross them."""
    n0 = len(c.items)
    c.axes(*args, **kw)
    for it in c.items[n0:]:
        if it["kind"] == "label":
            it["halo"] = True


@figure("n5-conf-symmetric", size=(FULL * 0.55, 2.3), aspect="equal", alt=ALT)
def symmetric(c):
    c.view(-1.3, 2.35, -1.2, 2.05)
    halo_axes(c, -1.2, 2.25, -1.1, 1.95, xlabel=r"\operatorname{Re}", ylabel=r"\operatorname{Im}", xticks=[], yticks=[],
           zero="")
    c.circle((0, 0), 1, color="ink", width=1.0)
    for m, rho in CIRCLES:
        c.circle((m.real, m.imag), rho, color="accent", width=0.7)
    c.segment((-1.0, -0.5), (2.2, 1.1), color="muted", dash="dashed")
    n0 = len(c.items)
    c.point((0, 0), label="0", pos="below right")
    c.point((Z.real, Z.imag), label="z", pos="below right")
    c.point((ZS.real, ZS.imag), label="z^*", pos="below right")
    for it in c.items[n0:]:
        if it["kind"] == "label":
            it["halo"] = True  # the circles run close to the point labels
