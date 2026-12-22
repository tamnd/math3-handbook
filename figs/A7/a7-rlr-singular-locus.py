"""A7, Chapter 11, fig:rlr-singular-locus. The surface x^2 = y^2 z with its line of singular points.

The points (us, u, s^2) lie on the surface, and for z < 0 only the points with x = y = 0 do. The program checks this, and
that the gradient (2x, -2yz, -y^2) vanishes on the surface exactly on the z-axis.
"""

import math

from mhb.figlib import WIDE, figure, tint

AZ, EL = math.radians(62), math.radians(24)
direction = (math.cos(EL) * math.cos(AZ), math.cos(EL) * math.sin(AZ), math.sin(EL))     # to the eye


def project(p):
    x, y, z = p
    u, v = -x * math.sin(AZ) + y * math.cos(AZ), x * math.cos(AZ) + y * math.sin(AZ)
    return (u, z * math.cos(EL) - v * math.sin(EL))


S1 = 1.15
at = lambda u, s: (u * s, u, s * s)
# The ray from (0, 0, h) to the eye meets the surface at r with r dz = (dx / dy)^2 - h. The drawn part has |y| <= 1,
# so the axis is hidden exactly for h between LOW and HIGH.
DX, DY, DZ = direction
HIGH = (DX / DY) ** 2
LOW = HIGH - DZ / DY
for h in (LOW + 0.01, 0.0, HIGH - 0.01):
    r = (HIGH - h) / DZ
    assert r > 0 and r * DY <= 1 and abs((r * DX) ** 2 - (r * DY) ** 2 * (h + r * DZ)) < 1e-9
U = [k / 6 for k in range(-6, 7)]
S = [S1 * k / 10 for k in range(-10, 11)]
grad = lambda x, y, z: (2 * x, -2 * y * z, -y * y)
for u in U:
    for s in S:
        x, y, z = at(u, s)
        assert abs(x * x - y * y * z) < 1e-12
        assert (max(map(abs, grad(x, y, z))) < 1e-12) == (abs(u) < 1e-12)
assert all(x * x - y * y * z > 0 for x, y in ((0.1, 0), (0, 0.1), (0.3, -0.2)) for z in (-0.5, -0.1))

ALT = ("A surface of two curved sheets that cross along the upper half of a thick black vertical line. The sheets get closer "
       "to each other downwards and close up at the middle of the line. Below the sheets the black line stands free. A sheet "
       "hides a short part of it, which is dotted.")


@figure("a7-rlr-singular-locus", size=(WIDE * 0.55, 2.8), alt=ALT)
def singular_locus(c):
    quads = []
    for u0, u1 in zip(U, U[1:]):
        for s0, s1 in zip(S, S[1:]):
            q = [at(u0, s0), at(u1, s0), at(u1, s1), at(u0, s1)]
            mid = [sum(p[i] for p in q) / 4 for i in range(3)]
            quads.append((sum(a * b for a, b in zip(mid, direction)), 0.8 if (s0 + s1) > 0 else 0.62, q))
    for _, k, q in sorted(quads, key=lambda e: e[0]):
        c.polygon([project(p) for p in q], fill=tint("accent", k), color=tint("accent", 0.45), width=0.2)
    c.segment(project((0, 0, -0.9)), project((0, 0, LOW)), color="ink", width=1.5)
    c.segment(project((0, 0, LOW)), project((0, 0, HIGH)), color=tint("ink", 0.4), width=0.8, dash="dotted")
    c.segment(project((0, 0, HIGH)), project((0, 0, S1 ** 2 + 0.25)), color="ink", width=1.5)
    c.label(project((0, 0, -0.9)), r"x = y = 0", pos="right", size="footnotesize", color="ink", gap=5)
