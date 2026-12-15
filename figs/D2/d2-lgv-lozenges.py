"""D2, Chapter 2, fig:lgv-lozenges. The plane partition ((2, 2, 1), (2, 1, 0)) as a lozenge tiling of a hexagon.

The hexagon has the sides a = 2, b = 3, c = 2, a, b, c, and it is the outline of the box seen along the direction
(1, 1, 1). The visible unit faces of the stack of cubes, of the floor and of the two back walls are rhombi of three
kinds, one for each pair of the directions e1, e2, e3 of the projected axes. The method: the program lists the faces,
checks that there are ab + bc + ca = 16 of them and that their unit triangles cover the hexagon once, and colours each
rhombus by its kind.
"""

from mhb.figlib import FULL, figure, style

A, B, C = 2, 3, 2
PI = [[2, 2, 1], [2, 1, 0]]
R3 = 3 ** 0.5 / 2
E1, E2, E3 = (R3, -0.5), (-R3, -0.5), (0.0, 1.0)


def proj(x, y, z):
    return (x * E1[0] + y * E2[0] + z * E3[0], x * E1[1] + y * E2[1] + z * E3[1])


def faces(pi):
    """The visible unit faces of the stack in the corner of the box, as (kind, corner, u, v) in space: "z" for the
    tops, "x" for the faces that look along +x, "y" for those that look along +y."""
    a, b = len(pi), len(pi[0])
    out = []
    for i in range(a):
        for j in range(b):
            out.append(("z", (i, j, pi[i][j]), (1, 0, 0), (0, 1, 0)))
    for j in range(b):
        for z in range(1, C + 1):
            x0 = sum(pi[i][j] >= z for i in range(a))
            out.append(("x", (x0, j, z - 1), (0, 1, 0), (0, 0, 1)))
    for i in range(a):
        for z in range(1, C + 1):
            y0 = sum(pi[i][j] >= z for j in range(b))
            out.append(("y", (i, y0, z - 1), (1, 0, 0), (0, 0, 1)))
    return out


def corners(f):
    _, p, u, v = f
    q = [p, tuple(p[k] + u[k] for k in range(3)), tuple(p[k] + u[k] + v[k] for k in range(3)),
         tuple(p[k] + v[k] for k in range(3))]
    return [proj(*t) for t in q]


def triangles(f):
    """The two unit triangles of a rhombus, by their centres; the short diagonal joins p and p + u + v."""
    p, pu, puv, pv = corners(f)
    return [(round((s[0] + t[0] + w[0]) / 3, 4), round((s[1] + t[1] + w[1]) / 3, 4))
            for s, t, w in ((p, pu, puv), (p, puv, pv))]


FACES = faces(PI)
assert all(PI[i][j] >= PI[i][j + 1] for i in range(A) for j in range(B - 1))
assert all(PI[i][j] >= PI[i + 1][j] for i in range(A - 1) for j in range(B))
assert len(FACES) == A * B + B * C + C * A
TRI = [t for f in FACES for t in triangles(f)]
assert len(set(TRI)) == len(TRI) == 2 * (A * B + B * C + C * A)
HEX = [proj(A, 0, 0), proj(A, B, 0), proj(0, B, 0), proj(0, B, C), proj(0, 0, C), proj(A, 0, C)]

TINT = {"z": "series1", "x": "series2", "y": "series3"}

ALT = ("A hexagon with the sides 2, 3, 2, 2, 3, 2, cut into sixteen rhombi with sides of length 1. The rhombi have "
       "three orientations, and each orientation has its own colour. The picture can be read as a stack of cubes in "
       "the corner of a box.")


@figure("d2-lgv-lozenges", size=(FULL, 1.8), alt=ALT)
def lozenges(c):
    for f in FACES:
        c.region(corners(f), color=TINT[f[0]], k=0.55, edge="ink", width=style.VECTOR)
    c.polygon(HEX, color="ink", width=style.CURVE)
    mid = lambda p, q: ((p[0] + q[0]) / 2, (p[1] + q[1]) / 2)
    c.label(mid(HEX[4], HEX[5]), "a", pos="above right")
    c.label(mid(HEX[0], HEX[1]), "b", pos="below right")
    c.label(mid(HEX[2], HEX[3]), "c", pos="left")
