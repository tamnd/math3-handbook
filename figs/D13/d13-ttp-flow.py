"""D13, Chapter 11, fig:ttp-flow. Left: a nowhere-zero Z4-flow on K4, with each edge ij (i < j) pointing from i to j.
Right: the same drawing with a coloring of its four faces by Z4 such that the value on each edge is the color on its
left minus the color on its right. Checked below: the flow law holds at each vertex mod 4, no value is 0, the four
face colors differ, and each edge value equals the difference of the colors of the faces on its two sides, where the
left side of an edge is found from the drawing."""

from mhb.figlib import figure

POS = {1: (0.0, 0.0), 2: (1.6, 0.0), 3: (0.8, 1.386), 4: (0.8, 0.462)}
PHI = {(1, 2): 1, (1, 3): 1, (1, 4): 2, (2, 3): 2, (2, 4): 3, (3, 4): 3}
for v in POS:
    inflow = sum(x for (i, j), x in PHI.items() if j == v)
    outflow = sum(x for (i, j), x in PHI.items() if i == v)
    assert (inflow - outflow) % 4 == 0
assert all(x % 4 for x in PHI.values())

# faces: the outer face O and the three inner triangles, each given by a point inside it
FACES = {"O": (0.8, -0.6), "124": (0.8, 0.15), "134": (0.5, 0.62), "234": (1.1, 0.62)}
COLOR = {"O": 0, "124": 1, "134": 3, "234": 2}
assert len(set(COLOR.values())) == 4


def side_face(e, sign):
    """The face just to the left (sign = 1) or right (sign = -1) of the edge e, by a point near its midpoint."""
    (x0, y0), (x1, y1) = POS[e[0]], POS[e[1]]
    mx, my = (x0 + x1) / 2, (y0 + y1) / 2
    nx, ny = -(y1 - y0), x1 - x0
    px, py = mx + sign * 0.02 * nx, my + sign * 0.02 * ny
    for name, tri in [("124", (1, 2, 4)), ("134", (1, 3, 4)), ("234", (2, 3, 4))]:
        a, b, c = (POS[t] for t in tri)

        def cross(p, q, r):
            return (q[0] - p[0]) * (r[1] - p[1]) - (q[1] - p[1]) * (r[0] - p[0])
        s = [cross(a, b, (px, py)), cross(b, c, (px, py)), cross(c, a, (px, py))]
        if all(t > 0 for t in s) or all(t < 0 for t in s):
            return name
    return "O"


for e, x in PHI.items():
    assert (COLOR[side_face(e, 1)] - COLOR[side_face(e, -1)] - x) % 4 == 0, e

OFF = {(1, 2): (0, -0.13), (1, 3): (-0.13, 0.07), (2, 3): (0.13, 0.07), (1, 4): (0.0, 0.11), (2, 4): (0.0, 0.11),
       (3, 4): (0.1, 0.0)}

ALT = ("Two copies of K4 drawn as a triangle with the vertices 1 at the lower left, 2 at the lower right and 3 at the "
       "top, and the vertex 4 in the middle. Left: each edge is an arrow from the smaller to the larger vertex with "
       "a value: 12 carries 1, 13 carries 1, 14 carries 2, 23 carries 2, 24 carries 3 and 34 carries 3. Right: the "
       "edges without arrows, and a color number in each face: 0 outside, 1 in the lower triangle 1 2 4, 3 in the "
       "left triangle 1 3 4 and 2 in the right triangle 2 3 4.")


@figure("d13-ttp-flow", size=(4.6, 2.1), aspect="equal", alt=ALT)
def flow(c):
    for ox in (0.0, 2.6):
        def at(v):
            return (ox + POS[v][0], POS[v][1])
        if ox:
            for f, (x, y) in FACES.items():
                if f != "O":
                    tri = [at(int(t)) for t in f]
                    c.region(tri, color="accent", k=0.70 + 0.07 * COLOR[f])
                c.label((ox + x, y), str(COLOR[f]), pos="center", size="small")
        for e, x in PHI.items():
            p, q = at(e[0]), at(e[1])
            if ox:
                c.segment(p, q, color="ink", width=0.9)
                continue
            m = ((p[0] + q[0]) / 2, (p[1] + q[1]) / 2)
            c.segment(p, q, color="ink", width=0.9)
            c.arrow(p, (p[0] + 0.58 * (q[0] - p[0]), p[1] + 0.58 * (q[1] - p[1])), color="ink", width=0.9)
            c.label((m[0] + OFF[e][0], m[1] + OFF[e][1]), str(x), pos="center", size="scriptsize", color="accent")
        for v, pos in [(1, "below left"), (2, "below right"), (3, "above"), (4, "below")]:
            c.point(at(v), label=str(v), pos=pos, r=1.3, size="scriptsize")
