"""C7, Chapter 3, fig:spst-contraction. One contraction in the algorithm for a cheapest arborescence.

The digraph has the root r and the vertices 1 to 4. The program finds the cheapest arc into each vertex, checks that the
arcs into 1, 2 and 3 form a cycle, computes the reduced costs of the contracted digraph, and finds the cheapest
arborescence with the cost 14 by trying all choices of one arc into each vertex."""

from itertools import product

from mhb.figlib import FULL, figure

ARC = {"r1": 8, "r2": 6, "r4": 6, "12": 2, "23": 1, "31": 3, "34": 4, "42": 8}
CHEAP = {v: min((a for a in ARC if a[1] == v), key=ARC.get) for v in "1234"}
assert CHEAP == {"1": "31", "2": "12", "3": "23", "4": "34"}
RED = {a: c - ARC[CHEAP[a[1]]] for a, c in ARC.items()}
assert {a: RED[a] for a in ("r1", "r2", "42", "34", "r4")} == {"r1": 5, "r2": 4, "42": 6, "34": 0, "r4": 2}


def reaches(choice):
    into = {a[1]: a[0] for a in choice}
    for v in "1234":
        for _ in range(5):
            v = into.get(v, "r")
        if v != "r":
            return False
    return True


BEST = min((ch for ch in product(*[[a for a in ARC if a[1] == v] for v in "1234"]) if reaches(ch)),
           key=lambda ch: sum(ARC[a] for a in ch))
assert sorted(BEST) == ["23", "31", "34", "r2"] and sum(ARC[a] for a in BEST) == 14

ALT = ("Three digraphs. (a) The root r and the vertices 1, 2, 3, 4 with the arcs r to 1 cost 8, r to 2 cost 6, r to 4 cost 6, "
       "1 to 2 cost 2, 2 to 3 cost 1, 3 to 1 cost 3, 3 to 4 cost 4, 4 to 2 cost 8. The arcs 1 to 2, 2 to 3, 3 to 1 and 3 to 4 are "
       "thick. (b) The vertices r, w and 4, where w is large. Two arcs go from r to w with the costs 5 and 4, one from r to 4 "
       "with 2, one from w to 4 with 0 and one from 4 to w with 6. The arc r to w with 4 and the arc w to 4 are thick. (c) The "
       "digraph of (a) with the arcs r to 2, 2 to 3, 3 to 1 and 3 to 4 thick and the others thin and dashed.")
POS = {"r": (0, 0), "1": (1.5, 1.25), "2": (1.5, -1.25), "3": (2.9, 0), "4": (4.3, -1.25)}
R = 0.27
SIDE = {"r1": "above left", "r2": "above right", "r4": "below", "12": "right", "23": "above left", "31": "above right",
        "34": "above right", "42": "above"}


def ends(p, q, r0=R, r1=R):
    d = ((q[0] - p[0]) ** 2 + (q[1] - p[1]) ** 2) ** 0.5
    ux, uy = (q[0] - p[0]) / d, (q[1] - p[1]) / d
    return (p[0] + (r0 + 0.03) * ux, p[1] + (r0 + 0.03) * uy), (q[0] - (r1 + 0.03) * ux, q[1] - (r1 + 0.03) * uy)


def below(p, q, dip, r0=R, r1=R):
    """A curve from p to q that goes down by dip."""
    pts = []
    for i in range(41):
        t = i / 40
        x = p[0] + t * (q[0] - p[0])
        y = (1 - t) ** 2 * p[1] + 2 * t * (1 - t) * dip + t * t * q[1]
        if (x - p[0]) ** 2 + (y - p[1]) ** 2 > (r0 + 0.03) ** 2 and (x - q[0]) ** 2 + (y - q[1]) ** 2 > (r1 + 0.03) ** 2:
            pts.append((x, y))
    return pts


def vertex(c, p, name, r=R):
    c.circle(p, r, color="ink", fill="white", width=0.7)
    c.label(p, name, pos="center", size="footnotesize")


def look(thick, thin="solid"):
    return dict(color="accent", width=1.7) if thick else dict(color="ink", width=0.6, dash=thin)


def digraph(c, thick, thin="solid"):
    for a, w in ARC.items():
        kw = look(a in thick, thin)
        if a == "r4":
            pts = below(POS["r"], POS["4"], -3.6)
            c.path(pts, arrow="->", **kw)
            m = pts[len(pts) // 2]
        else:
            p, q = ends(POS[a[0]], POS[a[1]])
            c.arrow(p, q, **kw)
            m = ((p[0] + q[0]) / 2, (p[1] + q[1]) / 2)
        c.label(m, str(w), pos=SIDE[a], size="scriptsize", gap=2.4)
    for v, p in POS.items():
        vertex(c, p, v)


@figure("c7-spst-contraction", size=(FULL, 1.75), panels=3, alt=ALT)
def contraction(a, b, c):
    digraph(a, set(CHEAP.values()))
    a.caption = "cheapest arcs"
    r, w, four, big = POS["r"], (2.2, 0), POS["4"], 0.5
    for y, cost, thick in ((0.32, 5, False), (-0.32, 4, True)):
        p, q = ends((r[0], r[1] + y / 2), (w[0] - 0.1, w[1] + y), R, big - 0.08)
        b.arrow(p, q, **look(thick))
        b.label(((p[0] + q[0]) / 2, (p[1] + q[1]) / 2), str(cost), pos="above" if y > 0 else "below", size="scriptsize", gap=2.2)
    pts = below(r, four, -3.6)
    b.path(pts, arrow="->", **look(False))
    b.label(pts[len(pts) // 2], "2", pos="below", size="scriptsize", gap=2.4)
    for s, cost, thick, pos in ((0.13, 0, True, "above right"), (-0.13, 6, False, "below left")):
        p, q = ends((w[0] + 0.51 * s * 1.0, w[1] + 0.86 * s), (four[0] + 0.51 * s, four[1] + 0.86 * s), big, R)
        if not thick:
            p, q = q, p
        b.arrow(p, q, **look(thick))
        b.label(((p[0] + q[0]) / 2, (p[1] + q[1]) / 2), str(cost), pos=pos, size="scriptsize", gap=2.4)
    vertex(b, r, "r")
    vertex(b, w, "w", big)
    vertex(b, four, "4")
    b.caption = "contracted, reduced costs"
    digraph(c, set(BEST), "dashed")
    c.caption = "expanded: cost 14"
