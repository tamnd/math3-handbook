"""G14, Chapter 5, fig:sdua-residues. The map u = z^2 and the residues of a form over the point u = 1."""

from fractions import Fraction

import numpy as np

from mhb.figlib import FULL, figure


def residue(z):
    """The residue of (3z + 1)/(z^2 - 1) dz at a simple pole z: the numerator over the derivative 2z."""
    assert z * z == 1
    return Fraction(3 * z + 1, 2 * z)


UP = {1: residue(1), -1: residue(-1)}
assert UP == {1: 2, -1: 1}
# Tr(omega) = 3/(u - 1) du, from the sum over z and -z; compare at some points
for z in (Fraction(3), Fraction(1, 2), Fraction(-5, 7)):
    total = sum((3 * w + 1) / (2 * w * (w * w - 1)) for w in (z, -z))
    assert total == 3 / (z * z - 1)
DOWN = sum(UP.values())
S, H = 2.3, 0.95              # the scales of u and z

ALT = ("Above, the curve u = z^2, a parabola that opens to the right. The points z = 1 and z = -1 on it are marked "
       "with the residues 2 and 1. A dashed vertical line through both goes down to the point Q on a horizontal "
       "line, which is marked with the residue 3.")


@figure("g14-sdua-residues", size=(4.6, 2.75), alt=ALT)
def residues(c):
    z = np.linspace(-1.5, 1.5, 121)
    c.polyline([(S * a * a, H * a) for a in z], color="ink", width=1.4)
    y = -2.6
    c.segment((-1.0, y), (S * 2.25, y), color="ink", width=1.4)
    c.segment((S, y), (S, H), color="muted", width=0.7, dash="dashed")
    for a, name in ((1, "z = 1"), (-1, "z = -1")):
        c.point((S, H * a), color="accent", r=2.6)
        c.label((S - 0.05, H * a + 0.08 * a), name, pos="above left" if a > 0 else "below left", size="small")
        c.label((S + 0.1, H * a - 0.1 * a), rf"\operatorname{{Res}} = {UP[a]}", size="small",
                pos="below right" if a > 0 else "above right", color="accent")
    c.point((S, y), color="accent", r=2.6)
    c.label((S, y - 0.08), "Q", pos="below", size="small")
    c.label((S + 0.1, y + 0.08), rf"\operatorname{{Res}} = {DOWN}", pos="above right", size="small", color="accent")
    c.arrow((0.0, -0.75), (0.0, y + 0.35), width=0.9)
    c.label((-0.08, (y - 0.4) / 2), "u = z^2", pos="left", size="small")
