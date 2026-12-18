"""N10, Chapter 9, fig:hors-cones. The cones of prop:hors-cones for the Hénon map F(u, w) = (a - u^2 + b w, u) with
a = 5 and b = 0.3. (a) The square Q, the vertical bands m <= |u| <= R that contain the invariant set, m = 1.0620,
and the 256 points z with F^8(z) = z; at the two fixed points the unstable cone C^u = {|v_2| <= |v_1|} (shaded) and
the stable cone C^s = {|v_1| <= |v_2|} (outlined). (b) Vectors at the fixed point p_1 = (1.9133, 1.9133): the cone C^u,
its image DF(p_1) C^u, the thin wedge of the slopes from -0.2836 to -0.2423, and the unstable direction E^u with the
slope -0.2562.

The program checks m, the fixed points u^2 + (1 - b) u - a = 0, that every one of the 256 periodic points has
|u| >= m, that DF(p) maps the edges (1, 1) and (1, -1) of C^u into C^u and stretches the first coordinate by at
least 2m - b = 1.8239 at each of them, and that the edges of DF^2 C^u have slopes within 0.003 of E^u.
"""

import math

from n10hors import floor, henon, orbit, radius, words

from mhb.figlib import FULL, figure, style

A, B = 5.0, 0.3
R, M = radius(A, B), floor(A, B)
F = henon(A, B)
assert abs(M - 1.06197) < 1e-5
FIX = [(-(1 - B) + s * math.sqrt((1 - B) ** 2 + 4 * A)) / 2 for s in (1, -1)]
assert abs(FIX[0] - 1.91329) < 1e-5 and abs(FIX[1] + 2.61329) < 1e-5
for u in FIX:
    q = F((u, u))
    assert abs(q[0] - u) < 1e-12

PTS = []
for w in words(8):
    u = orbit(A, B, w)
    assert all(abs(x) >= M for x in u)
    PTS.append((u[0], u[-1]))


def dF(u, v):
    return (-2 * u * v[0] + B * v[1], v[0])


for x, _ in PTS:
    for v in ((1, 1), (1, -1)):
        d = dF(x, v)
        assert abs(d[1]) <= abs(d[0]) and abs(d[0]) >= (2 * M - B) - 1e-12

U = FIX[0]
LAM = (-2 * U - math.sqrt(4 * U * U + 4 * B)) / 2
EU = 1 / LAM
assert abs(EU + 0.2562) < 1e-4
EDGES = [[(1, 1), (1, -1)]]
for _ in range(2):
    EDGES.append([dF(U, v) for v in EDGES[-1]])
for v in EDGES[2]:
    assert abs(v[1] / v[0] - EU) < 0.003
assert abs(EDGES[1][0][1] / EDGES[1][0][0] + 0.2836) < 1e-4 and abs(EDGES[1][1][1] / EDGES[1][1][0] + 0.2423) < 1e-4


SY = 1.0


def sector(e1, e2, r=1.0):
    """The double sector between the lines of e1 and e2, cut to the disc of radius r."""
    out = []
    for sgn in (1, -1):
        a1, a2 = math.atan2(sgn * e1[1], sgn * e1[0]), math.atan2(sgn * e2[1], sgn * e2[0])
        if a2 < a1:
            a1, a2 = a2, a1
        if a2 - a1 > math.pi:
            a1, a2 = a2, a1 + 2 * math.pi
        out.append([(0, 0)] + [(r * math.cos(a1 + (a2 - a1) * t / 30), r * math.sin(a1 + (a2 - a1) * t / 30))
                               for t in range(31)])
    return out


def cross(c, p, s=0.32):
    for piece in sector((1, 1), (1, -1), s):
        c.region([(p[0] + x, p[1] + y) for x, y in piece], k=0.55)
    for piece in sector((1, 1), (-1, 1), s):
        c.path([(p[0] + x, p[1] + y) for x, y in piece], color="ink", width=style.CONSTR, closed=True)


ALT = ("Two panels. Left: a square with two shaded vertical bands near its left and right sides, many small dots "
       "inside the bands, and at two dots on the diagonal a small bow tie of a shaded horizontal double cone and "
       "an outlined vertical double cone. Right: a horizontal double cone of half angle 45 degrees, lightly shaded, "
       "a thin darker double wedge inside it sloping gently down to the right, and a dashed line along the wedge.")


@figure("n10-hors-cones", size=(FULL, 2.5), panels=2, share=False, alt=ALT)
def cones(a, b):
    a.view(-3.4, 3.4, -3.4, 3.4)
    for s in (1, -1):
        a.region([(s * M, -R), (s * R, -R), (s * R, R), (s * M, R)], color="muted", k=0.85)
    a.path([(-R, -R), (R, -R), (R, R), (-R, R)], color="ink", width=style.VECTOR, closed=True)
    for p in PTS:
        a.point(p, r=0.45, color="muted")
    for u in FIX:
        cross(a, (u, u))
        a.point((u, u), r=1.2)
    a.label((FIX[0], FIX[0]), "p_1", pos="above left", size="scriptsize", halo=True)
    a.label((FIX[1], FIX[1]), "p_0", pos="below right", size="scriptsize", halo=True)
    a.label((-M, -R), "-m", pos="below", size="scriptsize")
    a.label((M, -R), "m", pos="below", size="scriptsize")
    b.view(-1.25, 1.25, -1.15, 1.15)
    for k, (e1, e2) in enumerate(EDGES[:2]):
        for piece in sector((e1[0], SY * e1[1]), (e2[0], SY * e2[1]), 1.0):
            b.region(piece, k=(0.85, 0.3)[k], edge="accent", width=style.CONSTR)
    b.path([(-1.15, -1.15 * SY * EU), (1.15, 1.15 * SY * EU)], color="ink", width=style.CTRL, dash="dashed")
    b.label((0.3, 0.75), "C^u", pos="center", size="footnotesize")
    b.label((1.1, 1.1 * SY * EU), "E^u", pos="right", size="footnotesize")
    b.label((-0.97, 0.28), "DF\\,C^u", pos="above left", size="scriptsize")
    a.caption = "$Q$ and the cones"
    b.caption = "$DF(p_1)\\,C^u \\subset C^u$"
