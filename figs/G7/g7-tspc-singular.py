"""G7, Chapter 5, fig:tspc-singular. The singular loci of a cone, of two planes, and of the umbrella x^2 = y^2 z.

The program checks at the drawn points that the gradient vanishes on the surface exactly on the marked set.
"""

import math

from mhb.figlib import WIDE, figure, tint

cone = (lambda x, y, z: z * z - x * x - y * y, lambda x, y, z: (-2 * x, -2 * y, 2 * z))    # xz = y^2 with an upright axis
planes = (lambda x, y, z: x * y, lambda x, y, z: (y, x, 0))
umbrella = (lambda x, y, z: x * x - y * y * z, lambda x, y, z: (2 * x, -2 * y * z, -y * y))
zero = lambda v: max(map(abs, v)) < 1e-12

N = 40
ring = [(math.cos(2 * math.pi * i / N), math.sin(2 * math.pi * i / N)) for i in range(N + 1)]
U = [k / 5 for k in range(-5, 6)]
S = [1.1 * k / 6 for k in range(-6, 7)]
at = lambda u, s: (u * s, u, s * s)
for a, b in ring:
    for r in (-1, 0, 0.5):
        q = (a * r, b * r, r)
        assert abs(cone[0](*q)) < 1e-12 and zero(cone[1](*q)) == (r == 0)
for u in U:
    for s in S:
        assert abs(umbrella[0](*at(u, s))) < 1e-12 and zero(umbrella[1](*at(u, s))) == (u == 0)
        assert planes[0](u, 0, s) == 0 and zero(planes[1](u, 0, s)) == (u == 0)

# The ray from (0, 0, h) to the eye meets the umbrella at the distance r with r dz = (dx/dy)^2 - h. The drawn part has
# |y| <= 1, so it hides the points of the axis with h between LOW and HIGH.
AZ, EL = 62, 24
a0, e0 = math.radians(AZ), math.radians(EL)
EYE = (math.cos(e0) * math.cos(a0), math.cos(e0) * math.sin(a0), math.sin(e0))
HIGH = (EYE[0] / EYE[1])**2
LOW = HIGH - EYE[2] / EYE[1]
for h in (LOW + 0.01, HIGH - 0.01):
    r = (HIGH - h) / EYE[2]
    assert 0 < r * EYE[1] <= 1 and abs(umbrella[0](r * EYE[0], r * EYE[1], h + r * EYE[2])) < 1e-9

ALT = ("Three surfaces. A double cone with a thick point at the vertex. Two upright planes that cross in a thick upright line. "
       "Two curved sheets that cross along the upper part of a thick upright line, and the lower part of the line stands free.")
EDGE = tint("accent", 0.5)


@figure("g7-tspc-singular", size=(WIDE * 0.95, 2.2), panels=3, view=(AZ, EL), alt=ALT)
def singular(a, b, c):
    for sgn in (1, -1):
        for (p, q), (p1, q1) in zip(ring, ring[1:]):
            a.polygon3([(0, 0, 0), (p, q, sgn), (p1, q1, sgn)], fill="accent", k=0.78 if sgn > 0 else 0.68, opacity=1.0,
                       edge=EDGE, width=0.2)
    a.point((0, 0, 0), color="ink", r=2.6)
    b.polygon3([(-1, 0, -1), (1, 0, -1), (1, 0, 1), (-1, 0, 1)], fill="accent", k=0.78, opacity=1.0, edge="muted")
    b.polygon3([(0, -1, -1), (0, 1, -1), (0, 1, 1), (0, -1, 1)], fill="accent", k=0.62, opacity=1.0, edge="muted")
    b.segment((0, 0, -1), (0, 0, 1), color="ink", width=1.6)
    quads = []
    for u0, u1 in zip(U, U[1:]):
        for s0, s1 in zip(S, S[1:]):
            m = [at(u0, s0), at(u1, s0), at(u1, s1), at(u0, s1)]
            quads.append((sum(sum(q[i] for q in m) * EYE[i] for i in range(3)), 0.8 if s0 + s1 > 0 else 0.62, m))
    for _, k, m in sorted(quads, key=lambda e: e[0]):
        c.path(m, fill=tint("accent", k), color=tint("accent", k - 0.1), width=0.2, closed=True)
    c.segment((0, 0, -0.95), (0, 0, LOW), color="ink", width=1.6)
    c.segment((0, 0, LOW), (0, 0, HIGH), color=tint("ink", 0.4), width=0.8, dash="dotted")
    c.segment((0, 0, HIGH), (0, 0, 1.45), color="ink", width=1.6)
    a.caption, b.caption, c.caption = "$xz = y^2$", "$xy = 0$", "$x^2 = y^2z$"
