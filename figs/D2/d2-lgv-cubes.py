"""D2, Chapter 2, fig:lgv-cubes. The plane partition ((2, 2, 1), (2, 1, 0)) in the 2 by 3 by 2 box as stacked cubes.

The entry pi_{ij} is the number of cubes stacked on the cell (i, j) of the floor; the rows run along the x-axis and
the columns along the y-axis, and the cubes sit in the corner of the box. The picture projects space to the plane
along the direction (1, 1, 1), so that a cube shows three faces: its top and the two faces that look along +x and +y.
The method: the program lists the visible unit faces of the stack, of the floor and of the two back walls, checks
that there are ab + bc + ca of them and that their unit triangles cover the hexagon with no overlap, and then draws
only the faces of cubes, with the outline of the box.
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

ALT = ("Left: a stack of eight unit cubes in the corner of a box drawn in perspective, with the outline of the box "
       "in grey. The tops of the cubes are in one colour and the two visible sides in two other colours. Right: the "
       "array of numbers with the rows 2 2 1 and 2 1 0, the heights of the stacks.")


@figure("d2-lgv-cubes", size=(FULL, 1.8), alt=ALT)
def cubes(c):
    c.polygon(HEX, color="muted", width=style.CTRL)
    for f in FACES:
        kind, p, _, _ = f
        cube = (kind == "z" and p[2] > 0) or (kind == "x" and p[0] > 0) or (kind == "y" and p[1] > 0)
        if cube:
            c.region(corners(f), color=TINT[kind], k=0.55, edge="ink", width=style.VECTOR)
    c.label((3.3, 1.0), r"\pi = \begin{pmatrix} 2 & 2 & 1 \\ 2 & 1 & 0 \end{pmatrix}", pos="center",
            box=(1.6, 0.55))
