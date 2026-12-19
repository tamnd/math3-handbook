"""S24, Chapter 4, fig:con-dandelin (02-con-ellipse.md).

Dandelin's spheres, seen from the side. The cone has the half-angle 30 degrees and the apex at the origin; the plane
through (0, 1) is tilted by 20 degrees. One sphere sits above the plane and one below, each touching the cone along a
circle (a horizontal chord in this view) and the plane at one point, a focus of the ellipse. The centres lie on the
axis at heights z0 with distance z0 sin 30 to the cone and the same distance to the plane.
"""
import math

from mhb.figlib import WIDE, figure

AL = math.radians(30)
TH = math.radians(20)
K = math.tan(AL)
n = (-math.sin(TH), math.cos(TH))  # unit normal of the plane z = 1 + x tan TH


def sphere(sign):
    # centre (0, z0): distance to plane |z0 - 1| cos TH equals radius z0 sin AL
    z0 = 1 / (1 - sign * math.sin(AL) / math.cos(TH))
    return z0, z0 * math.sin(AL)


Z_HI, R_HI = sphere(1)
Z_LO, R_LO = sphere(-1)
assert abs(Z_HI - 2.137) < 1e-3 and abs(Z_LO - 0.653) < 1e-3


def foot(z0, r):
    # foot of the perpendicular from (0, z0) to the plane
    s = (z0 - 1) * math.cos(TH)
    return (-s * n[0], z0 - s * n[1])


def end(xs):
    # where the plane z = 1 + x tan TH meets the generator x = xs k z
    z = 1 / (1 - xs * K * math.tan(TH))
    return (xs * K * z, z)


P1, P2 = end(-1), end(1)
F_HI, F_LO = foot(Z_HI, R_HI), foot(Z_LO, R_LO)
assert abs(math.dist(F_HI, (0, Z_HI)) - R_HI) < 1e-9 and abs(math.dist(F_LO, (0, Z_LO)) - R_LO) < 1e-9

ALT = ("Side view of a cone with its apex at the bottom, opening upward, and a tilted plane that cuts it in an "
       "ellipse, seen as a slanted segment. A small sphere sits in the cone below the plane and a large sphere above "
       "it. Each sphere touches the plane at one point, marked F1 for the small sphere and F2 for the large one, and "
       "touches the cone along a circle, drawn as a dashed horizontal chord.")


@figure("s24-con-dandelin", size=(WIDE, 3.0), aspect="equal", alt=ALT)
def dandelin(cv):
    H = 3.3
    cv.segment((0, 0), (-H * K, H), color="ink")
    cv.segment((0, 0), (H * K, H), color="ink")
    cv.segment((0, 0), (0, H), color="muted", dash="dashed")
    for z0, r in ((Z_HI, R_HI), (Z_LO, R_LO)):
        cv.circle((0, z0), r, color="ink")
        zt = z0 * math.cos(AL) ** 2
        xt = zt * K
        cv.segment((-xt, zt), (xt, zt), color="muted", dash="dashed")
    cv.segment(P1, P2, color="accent", width=1.8)
    cv.point(F_LO, color="accent")
    cv.label(F_LO, "F_1", pos=162, gap=9.5, color="accent")   # in the gap between the line and the large sphere
    cv.point(F_HI, "F_2", pos="below", color="accent")
    cv.point((0, 0), "V", pos="below", color="ink")
