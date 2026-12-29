"""D15, Chapter 1, fig:mcut-multigraph. A contraction that makes parallel edges and a loop, and the loop removed.

The multigraph has the vertices u, v, w, x and the edges uv twice, uw, vw, vx and wx. The program contracts one of the
two edges uv. The other one becomes a loop, which is removed; uw and vw become two parallel edges. It checks the
numbers of edges, 6 before and 4 after, and that every cut of the contracted multigraph has the same number of edges
as the cut of the multigraph with the same two sides.
"""

from itertools import combinations

from mhb.figlib import FULL, figure, style

EDGES = [("u", "v"), ("u", "v"), ("u", "w"), ("v", "w"), ("v", "x"), ("w", "x")]
GROUP = {"u": "uv", "v": "uv", "w": "w", "x": "x"}       # after the contraction of the first edge uv
AFTER = [(GROUP[a], GROUP[b]) for a, b in EDGES[1:]]
LOOPS = [e for e in AFTER if e[0] == e[1]]
KEPT = [e for e in AFTER if e[0] != e[1]]
assert len(EDGES) == 6 and LOOPS == [("uv", "uv")] and len(KEPT) == 4
assert sorted(KEPT).count(("uv", "w")) == 2


def size(edges, side):
    return sum(1 for a, b in edges if (a in side) != (b in side))


for k in (1, 2):
    for side in combinations(["uv", "w", "x"], k):
        full = {v for v in "uvwx" if GROUP[v] in side}
        assert size(KEPT, set(side)) == size(EDGES, full)

ALT = ("Three drawings from left to right with arrows between them. The first has the vertices u and v at the top "
       "and w and x at the bottom right and left. Two parallel edges join u and v, and one of them is thick and "
       "colored. Single edges join u to w, v to w, v to x and w to x. In the second, u and v are one vertex uv; "
       "the other edge between them is now a dashed loop at uv, and two parallel edges join uv to w. In the third, "
       "the loop is gone, and four edges are left: two from uv to w, one from uv to x and one from w to x.")

PICK, LOOP = "series1", "series4"


def arc(c, p, q, o, color="ink", width=style.VECTOR, dash="solid"):
    """An edge from p to q that bulges by o to its left."""
    (x0, y0), (x1, y1) = p, q
    dx, dy = x1 - x0, y1 - y0
    d = (dx * dx + dy * dy) ** 0.5
    mx, my = (x0 + x1) / 2 - o * dy / d, (y0 + y1) / 2 + o * dx / d
    pts = [((1 - t) ** 2 * x0 + 2 * t * (1 - t) * mx + t * t * x1,
            (1 - t) ** 2 * y0 + 2 * t * (1 - t) * my + t * t * y1) for t in (i / 24 for i in range(25))]
    c.path(pts, color=color, width=width, dash=dash)


def vertex(c, p, name, pos):
    c.point(p, r=2.4)
    c.label(p, name, pos=pos, size="footnotesize")


@figure("d15-mcut-multigraph", size=(FULL, 1.7), aspect="equal", alt=ALT)
def draw(c):
    u, v, w, x = (0.0, 1.0), (1.0, 1.0), (1.0, 0.0), (0.0, 0.0)
    arc(c, u, v, 0.14, color=PICK, width=style.CURVE)
    arc(c, u, v, -0.14)
    for p, q in ((u, w), (v, w), (v, x), (w, x)):
        c.segment(p, q, width=style.VECTOR)
    for p, n, pos in ((u, "u", "above left"), (v, "v", "above right"), (w, "w", "below right"),
                      (x, "x", "below left")):
        vertex(c, p, n, pos)
    c.arrow((1.35, 0.5), (1.95, 0.5), width=style.VECTOR)
    for ox, loop in ((2.3, True), (4.6, False)):
        uv, w2, x2 = (ox + 0.5, 1.0), (ox + 1.0, 0.0), (ox + 0.0, 0.0)
        arc(c, uv, w2, 0.12)
        arc(c, uv, w2, -0.12)
        c.segment(uv, x2, width=style.VECTOR)
        c.segment(w2, x2, width=style.VECTOR)
        if loop:
            c.circle((ox + 0.5, 1.22), 0.22, color=LOOP, width=style.VECTOR, dash="dashed")
            c.arrow((ox + 1.35, 0.5), (ox + 1.95, 0.5), width=style.VECTOR)
        vertex(c, uv, "uv", "left" if loop else "above")
        vertex(c, w2, "w", "below right")
        vertex(c, x2, "x", "below left")
