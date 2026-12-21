"""A9, Chapter 4, fig:kill-signature. The surfaces kappa(x, x) = -1 in so_3 and in sl_2(R).

In so_3 the surface is 2|u|^2 = 1, a sphere of radius 1/sqrt(2). In sl_2(R), for x = p h + q (e + f) + r (e - f), it is
8(r^2 - p^2 - q^2) = 1, a hyperboloid with two sheets. The program checks both formulas from the bracket tables, and
that the drawn points lie on the surfaces. Both are drawn in parallel projection from a direction above the front.
"""

import math
from fractions import Fraction

from mhb.figlib import FULL, figure, tint


def killing(d, br):
    """The matrix of tr(ad x_i ad x_j) from br(i, j), the coordinates of [x_i, x_j]."""
    ad = [[br(i, a) for a in range(d)] for i in range(d)]   # ad[i][a][b] is the coefficient of x_b in [x_i, x_a]
    return [[sum(ad[i][a][b] * ad[j][b][a] for a in range(d) for b in range(d)) for j in range(d)] for i in range(d)]


def table(d, rules):
    """The bracket of a table {(i, j): {l: c}} with i < j, extended by skew symmetry."""
    def br(i, j):
        sign, r = (1, rules.get((i, j))) if (i, j) in rules else (-1, rules.get((j, i), {}))
        return [Fraction(sign * r.get(l, 0)) for l in range(d)]
    return br


SO3 = killing(3, table(3, {(0, 1): {2: 1}, (1, 2): {0: 1}, (0, 2): {1: -1}}))
assert SO3 == [[-2 if i == j else 0 for j in range(3)] for i in range(3)]
SL2 = killing(3, table(3, {(0, 1): {0: -2}, (0, 2): {1: 1}, (1, 2): {2: -2}}))   # the basis e, h, f
NEW = [(0, 1, 0), (1, 0, 1), (1, 0, -1)]   # h, e + f and e - f
FORM = [[sum(u[i] * SL2[i][j] * v[j] for i in range(3) for j in range(3)) for v in NEW] for u in NEW]
assert FORM == [[8, 0, 0], [0, 8, 0], [0, 0, -8]]

PHI = math.radians(20)
CO, SI = math.cos(PHI), math.sin(PHI)


def proj(p):   # the first axis goes right, the second away from the eye, the third up
    return (p[0], p[2] * CO + p[1] * SI)


def ring(rho, z, a0, a1, n=60):
    ts = [math.radians(a0 + (a1 - a0) * k / n) for k in range(n + 1)]
    return [proj((rho * math.cos(t), rho * math.sin(t), z)) for t in ts]


R = 1 / math.sqrt(2)
V, TOP = math.sqrt(1 / 8), 0.95      # the height of a vertex, and the height where the drawing cuts the sheets
RIM = math.sqrt(TOP ** 2 - 1 / 8)
assert abs(8 * (TOP ** 2 - RIM ** 2) - 1) < 1e-12


def outline(sign):
    """The outline of one sheet: the points whose normal is at a right angle to the line of sight."""
    t = SI / CO
    z0 = math.sqrt(1 / 8 / (1 - t * t))
    right = []
    for k in range(61):
        z = z0 + (TOP - z0) * (k / 60) ** 2
        x = math.sqrt(max(z * z * (1 - t * t) - 1 / 8, 0))
        assert abs(8 * (z * z - x * x - (z * t) ** 2) - 1) < 1e-9
        right.append((x, sign * (z * CO - z * t * SI)))
    return [(-x, y) for x, y in reversed(right)] + right


ALT = ("Two surfaces in space with three axes each. Left, named so_3: a sphere around the origin with the axes u_1, u_2, "
       "u_3. Right, named sl_2(R): a hyperboloid with two sheets, two bowls that open up and down along the axis r, with "
       "the axes p and q between them. No sheet meets the plane of p and q.")


def axes(c, names, up, low, side, start):
    c.arrow(proj((0, 0, start)), proj((0, 0, up)), color="muted", width=0.5)
    c.arrow(proj((side[0], 0, 0)), proj((1.15, 0, 0)), color="muted", width=0.5)
    c.arrow(proj((0, -side[1], 0)), proj((0, -1.9, 0)), color="muted", width=0.5)
    c.label(proj((1.15, 0, 0)), names[0], pos="right", size="footnotesize")
    c.label(proj((0, -1.9, 0)), names[1], pos="left", size="footnotesize")
    c.label(proj((0, 0, up)), names[2], pos="above", size="footnotesize")


@figure("a9-kill-signature", size=(FULL, 2.7), panels=2, alt=ALT)
def signature(left, right):
    c = left
    c.circle((0, 0), R, fill=tint("accent", 0.85), color="accent", width=1.0)
    c.path(ring(R, 0, 0, 180), color="accent", width=0.6, dash="dashed")
    c.path(ring(R, 0, 180, 360), color="accent", width=0.6)
    axes(c, ("u_1", "u_2", "u_3"), 1.15, 0, (R, R), R * CO)
    c.point((0, 0), color="ink", r=1.2)
    c.label((-1.25, 1.0), r"\mathfrak{so}_3", pos="right", size="footnotesize")
    c = right
    lower = outline(-1)
    c.path(lower + ring(RIM, -TOP, 0, -180)[1:-1], closed=True, fill=tint("accent", 0.85), color=None)
    c.path(lower, color="accent", width=1.0)
    c.path(ring(RIM, -TOP, 180, 360), color="accent", width=0.8)
    c.path(ring(RIM, -TOP, 0, 180), color="accent", width=0.6, dash="dashed")
    upper = outline(1)
    c.path(upper + ring(RIM, TOP, 0, 180)[1:-1], closed=True, fill=tint("accent", 0.85), color=None)
    c.path(ring(RIM, TOP, 0, 360, 120), closed=True, fill=tint("accent", 0.93), color="accent", width=0.8)
    c.path(upper, color="accent", width=1.0)
    axes(c, ("p", "q", "r"), 1.35, 0, (0, 0), 0)
    c.segment(proj((-1.0, 0, 0)), (0, 0), color="muted", width=0.5)
    c.point((0, 0), color="ink", r=1.2)
    c.label((-1.45, 1.0), r"\mathfrak{sl}_2(\mathbb{R})", pos="center", size="footnotesize")
