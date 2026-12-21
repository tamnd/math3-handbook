"""A8, Chapter 2, fig:msk-ellipse. The integer matrices of S_3 on the plane, a circle they move, and an ellipse they keep.

The six matrices of the plane of the triangle in the basis v_1, v_2 of Chapter 1 are drawn as maps of R^2 in the
standard coordinates. The program checks that they form a group, that H = (1/6) sum_g rho(g)^T rho(g) is
[[4/3, -2/3], [-2/3, 4/3]], that x^T H x is invariant under all six, that the six points +-v_1, +-v_2, +-v_3 lie on the
ellipse x^T H x = 4/3, and that the unit circle is not invariant, since rho(r) sends v_2 = (0, 1) to (-1, -1).
"""

import math
from fractions import Fraction

from mhb.figlib import FULL, figure


def mul(a, b):
    return [[sum(a[i][k] * b[k][j] for k in range(2)) for j in range(2)] for i in range(2)]


def app(a, v):
    return (a[0][0] * v[0] + a[0][1] * v[1], a[1][0] * v[0] + a[1][1] * v[1])


I = [[1, 0], [0, 1]]
R = [[0, -1], [1, -1]]
S3 = [[0, 1], [1, 0]]
G = [I, R, mul(R, R), S3, mul(S3, R), mul(R, S3)]
assert all(mul(g, h) in G for g in G for h in G) and len({str(g) for g in G}) == 6
H = [[Fraction(sum(mul([list(r) for r in zip(*g)], g)[i][j] for g in G), 6) for j in range(2)] for i in range(2)]
assert H == [[Fraction(4, 3), Fraction(-2, 3)], [Fraction(-2, 3), Fraction(4, 3)]]


def q(x):
    return sum(x[i] * H[i][j] * x[j] for i in range(2) for j in range(2))


TEST = [(1, 0), (0, 1), (2, -1), (3, 5)]
assert all(q(app(g, x)) == q(x) for g in G for x in TEST)
V = [(1, 0), (0, 1), (-1, -1)]
assert all(q(v) == Fraction(4, 3) for v in V)
assert app(R, (0, 1)) == (-1, -1) and app(R, (1, 0)) == (0, 1)

# The ellipse q = 4/3: H has the eigenvalue 2/3 on (1, 1) and 2 on (1, -1).
assert app(H, (1, 1)) == (Fraction(2, 3), Fraction(2, 3)) and app(H, (1, -1)) == (2, -2)
N = 120
ELL = []
for k in range(N):
    t = 2 * math.pi * k / N
    a, b = math.sqrt(2) * math.cos(t), math.sqrt(2 / 3) * math.sin(t)
    ELL.append(((a + b) / math.sqrt(2), (a - b) / math.sqrt(2)))
assert all(abs(float(q(p)) - 4 / 3) < 1e-9 for p in ELL)
CIRC = [(math.cos(2 * math.pi * k / N), math.sin(2 * math.pi * k / N)) for k in range(N)]
RCIRC = [app(R, p) for p in CIRC]

ALT = ("Two panels of the plane with the points v1 = (1, 0), v2 = (0, 1) and v3 = (-1, -1) and the triangle they form. "
       "Left: the unit circle and, dashed, its image under the rotation matrix of r, which is a different, tilted "
       "ellipse through (-1, -1). Right: the invariant ellipse through the six points plus or minus v1, v2, v3, "
       "which each of the six matrices maps onto itself.")


def base(c, ox):
    c.segment((ox - 1.7, 0), (ox + 1.7, 0), color="light", width=0.5)
    c.segment((ox, -1.6), (ox, 1.6), color="light", width=0.5)
    pts = [(ox + v[0], v[1]) for v in V]
    c.polygon(pts, color="ink", width=0.6)
    for p, name, pos in zip(pts, ["v_1", "v_2", "v_3"], ["below right", "above left", "below left"]):
        c.point(p, name, pos=pos, size="footnotesize")


@figure("a8-msk-ellipse", size=(FULL, 1.9), alt=ALT)
def ellipse(c):
    base(c, 0)
    c.path(CIRC, color="series1", width=1.1, closed=True)
    c.path(RCIRC, color="series1", width=0.8, dash="dashed", closed=True)
    c.label((-2.2, 1.3), r"x^{\mathsf{T}}x = 1", pos="center", color="series1", size="footnotesize")
    c.label((-2.2, 0.8), r"\text{and its image under } r", pos="center", color="series1", size="scriptsize")
    ox = 6.6
    base(c, ox)
    c.path([(ox + p[0], p[1]) for p in ELL], color="series2", width=1.2, closed=True)
    for v in V:
        c.point((ox - v[0], -v[1]), None, color="series2")
    c.label((ox + 2.9, 1.3), r"x^{\mathsf{T}}Hx = \tfrac{4}{3}", pos="center", color="series2", size="footnotesize")
    c.label((ox + 2.9, 0.8), r"\text{kept by all six}", pos="center", color="series2", size="scriptsize")
