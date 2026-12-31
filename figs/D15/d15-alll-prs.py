"""D15, Chapter 8, fig:alll-prs. One run of sink popping on the cube.

The vertex v of the cube has the binary digits b0, b1, b2 of v as its coordinates, and the edges are listed as in
the function cube() of examples/D15/lll: [0 1] [0 2] [0 4] [1 3] [1 5] [2 3] [2 6] [3 7] [4 5] [4 6] [5 7] [6 7].
The value 0 of an edge [u v] points it from u to v. The three states are those of the test TestFigurePRS, which
runs PRS with the generator rand.NewPCG(2026, 13) of Go. The program checks the sinks and the edges drawn again in
each round, that a round changes no other edge, and the counts 962 and 2232 of ex:alll-cube.
"""

from mhb.figlib import FULL, figure, style

EDGES = [(v, v | b) for v in range(8) for b in (1, 2, 4) if v & b == 0]
assert EDGES == [(0, 1), (0, 2), (0, 4), (1, 3), (1, 5), (2, 3), (2, 6), (3, 7), (4, 5), (4, 6), (5, 7), (6, 7)]

STATES = [
    [0, 1, 0, 0, 0, 0, 0, 1, 1, 1, 1, 1],
    [0, 1, 1, 0, 0, 0, 0, 0, 1, 0, 1, 1],
    [0, 1, 1, 0, 0, 0, 0, 0, 1, 1, 1, 1],
]


def arcs(x):
    return [(u, v) if x[e] == 0 else (v, u) for e, (u, v) in enumerate(EDGES)]


def sinks(x):
    tails = {a for a, _ in arcs(x)}
    return [v for v in range(8) if v not in tails]


def redraw(x):
    k = sinks(x)
    return [e for e, (u, v) in enumerate(EDGES) if u in k or v in k]


assert sinks(STATES[0]) == [3, 4] and redraw(STATES[0]) == [2, 3, 5, 7, 8, 9]
assert sinks(STATES[1]) == [6] and redraw(STATES[1]) == [6, 9, 11]
assert sinks(STATES[2]) == []
for i in range(2):
    keep = set(range(12)) - set(redraw(STATES[i]))
    assert all(STATES[i][e] == STATES[i + 1][e] for e in keep)

Z0 = Z1 = 0
for s in range(1 << 12):
    k = sinks([(s >> e) & 1 for e in range(12)])
    Z0 += not k
    Z1 += len(k) == 1
assert (Z0, Z1) == (962, 2232)

ALT = ("Three drawings of the cube, side by side, with the vertices 0 to 7. The vertex v sits at the corner whose "
       "coordinates are the binary digits of v: 0, 1, 2, 3 on the front square and 4, 5, 6, 7 on the back square, "
       "drawn up and to the right. Each edge is an arrow. In round 0 the vertices 3 and 4 are rings, since they are "
       "sinks, and the six edges at them are in colour. In round 1 the vertex 6 is a ring, and its three edges are "
       "in colour. In round 2 no vertex is a sink and all arrows are black.")


def pos(v):
    return ((v & 1) + 0.45 * ((v >> 2) & 1), ((v >> 1) & 1) + 0.38 * ((v >> 2) & 1))


def panel(c, i):
    x = STATES[i]
    red = set(redraw(x))
    k = sinks(x)
    for e, (a, b) in enumerate(arcs(x)):
        p, q = pos(a), pos(b)
        s = 0.1 if abs(p[0] - q[0]) + abs(p[1] - q[1]) > 0.6 else 0.14
        d = ((q[0] - p[0]), (q[1] - p[1]))
        n = (d[0] ** 2 + d[1] ** 2) ** 0.5
        u = (d[0] / n, d[1] / n)
        c.arrow((p[0] + s * u[0], p[1] + s * u[1]), (q[0] - s * u[0], q[1] - s * u[1]),
                color="series2" if e in red else "ink", width=style.CURVE)
    for v in range(8):
        p = pos(v)
        ang = {0: 225, 1: -45, 2: 135, 3: 135, 4: -60, 5: -45, 6: 135, 7: 45}[v]
        if v in k:
            c.point(p, r=3.2, hollow=True, color="series1")
        else:
            c.point(p, r=1.9)
        c.label(p, str(v), pos=ang, size="footnotesize", gap=4.0)
    words = {0: "round 0: sinks 3 and 4", 1: "round 1: sink 6", 2: "round 2: no sink"}[i]
    c.text((0.72, -0.42), words, size="footnotesize")


@figure("d15-alll-prs", size=(FULL, 1.75), panels=3, alt=ALT)
def draw(a, b, c):
    for i, cv in enumerate((a, b, c)):
        panel(cv, i)
