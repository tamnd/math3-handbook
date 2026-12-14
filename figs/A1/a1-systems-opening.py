"""A1, Chapter 2, fig:systems-opening.

The opening figure of Chapter 2, the two pictures of the system x + y + z = 6, 2x + y - z = 1,
x - y + 2z = 5. (a) The row picture: the three planes, cut off by a box. Each pair of planes meets in
a line (grey), and the three lines pass through the one point (1, 2, 3) that lies on all three planes
(accent). (b) The column picture: the columns a1 = (1, 2, 1), a2 = (1, 1, -1), a3 = (1, -1, 2) in grey,
and a1 + 2 a2 + 3 a3 head to tail in the accent, which ends at b = (6, 1, 5). The point is found by
exact elimination and checked in the three equations and in the sum of columns before it is drawn."""

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _c2 import ARROW, CONSTR, VECTOR, View, box_edges, f, line_in_box, meet_line, panel_label, plane_in_box, pt, solve3  # noqa: E402

ROWS = [(1, 1, 1, 6), (2, 1, -1, 1), (1, -1, 2, 5)]
LABELS = ["x + y + z = 6", "2x + y - z = 1", "x - y + 2z = 5"]
LO, HI = (-1.0, 0.0, 1.0), (3.0, 4.0, 5.0)
FILLS = ["accent!14", "muted!20", "ink!7"]
EDGES = ["accent!60", "muted", "ink!60"]
V = View(azimuth=32, elevation=20, scale=0.95)


def tikz() -> str:
    x = solve3([list(r) for r in ROWS])
    assert all(sum(a * b for a, b in zip(r[:3], x)) == r[3] for r in ROWS)
    out = []
    for p, q in box_edges(LO, HI):
        out.append(f"\\draw[muted!50, {CONSTR}] {pt(V(p))} -- {pt(V(q))};")
    polys = []
    for k, r in enumerate(ROWS):
        poly = plane_in_box(r[:3], r[3], LO, HI)
        c = tuple(sum(p[i] for p in poly) / len(poly) for i in range(3))
        polys.append((V.depth(c), k, poly))
    for _, k, poly in sorted(polys):          # far planes first
        path = " -- ".join(pt(V(p)) for p in poly)
        out.append(f"\\filldraw[fill={FILLS[k]}, fill opacity=0.8, draw={EDGES[k]}, {CONSTR}] {path} -- cycle;")
    for k, r in enumerate(ROWS):
        poly = [V(p) for p in plane_in_box(r[:3], r[3], LO, HI)]
        key = [lambda q: q[1], lambda q: -q[0], lambda q: q[0]][k]
        anchor = ["south", "east", "west"][k]
        out.append(f"\\node[ink, font=\\small, anchor={anchor}] at {pt(max(poly, key=key))} {{${LABELS[k]}$}};")
    for i in range(3):
        for j in range(i + 1, 3):
            p0, v = meet_line(ROWS[i][:3], ROWS[i][3], ROWS[j][:3], ROWS[j][3])
            a, b = line_in_box(p0, v, LO, HI)
            out.append(f"\\draw[ink!70, {VECTOR}] {pt(V(a))} -- {pt(V(b))};")
    out.append(f"\\fill[accent] {pt(V(x))} circle (3.2pt);")
    out.append(f"\\node[accent, fill=white, inner sep=1.5pt, font=\\small, right=7pt] at {pt(V(x))} {{$({', '.join(str(t) for t in x)})$}};")
    corners = [V((a, b, c)) for a in (LO[0], HI[0]) for b in (LO[1], HI[1]) for c in (LO[2], HI[2])]
    low = min(min(q[1] for q in corners), min(W(p)[1] for p in [(3, 4, -1), (0, 4.2, 0)]) - 0.3) - 0.35
    mid = V(tuple((a + b) / 2 for a, b in zip(LO, HI)))[0]
    out.append(panel_label(mid, low, "a", "row picture"))
    out += columns(x, 10.2, low)
    return "\n".join(out)


W = View(azimuth=140, elevation=22, scale=0.75)


def columns(x, dx, low):
    """The column picture: x1 a1 + x2 a2 + x3 a3 = b, drawn head to tail."""
    cols = [tuple(r[k] for r in ROWS) for k in range(3)]
    b = tuple(r[3] for r in ROWS)
    assert tuple(sum(x[k] * cols[k][i] for k in range(3)) for i in range(3)) == b

    def P(p):
        a = W(p)
        return f"({f(a[0] + dx)},{f(a[1])})"
    out = []
    for k, name in enumerate("xyz"):
        e = [0, 0, 0]
        e[k] = [5.0, 4.2, 6.5][k]
        out.append(f"\\draw[muted, {CONSTR}, {ARROW}] {P((0, 0, 0))} -- {P(e)} node[muted, font=\\small, "
                   f"anchor={['south east', 'north east', 'south'][k]}] {{${name}$}};")
    for k in range(3):
        out.append(f"\\draw[muted, {VECTOR}, {ARROW}] {P((0, 0, 0))} -- {P(cols[k])};")
    names = ["\\mathbf{a}_1", "2\\mathbf{a}_2", "3\\mathbf{a}_3"]
    anchors = ["south", "south east", "east"]
    p = (0, 0, 0)
    for k in range(3):
        q = tuple(p[i] + x[k] * cols[k][i] for i in range(3))
        m = tuple((p[i] + q[i]) / 2 for i in range(3))
        out.append(f"\\draw[accent, {VECTOR}, {ARROW}] {P(p)} -- {P(q)};")
        out.append(f"\\node[accent, font=\\small, anchor={anchors[k]}] at {P(m)} {{${names[k]}$}};")
        p = q
    out.append(f"\\draw[ink, {VECTOR}, {ARROW}] {P((0, 0, 0))} -- {P(b)};")
    out.append(f"\\node[ink, font=\\small, anchor=south] at {P(b)} {{$\\mathbf{{b}} = (6, 1, 5)$}};")
    for k, name in enumerate(["\\mathbf{a}_1", "\\mathbf{a}_2", "\\mathbf{a}_3"]):
        if k == 0:
            continue
        out.append(f"\\node[muted, font=\\small, anchor={['', 'north', 'west'][k]}] at {P(cols[k])} {{${name}$}};")
    xs = [W(c)[0] for c in [(0, 0, 0), (5, 0, 0), (0, 5, 0), (3, 4, -1), b]]
    out.append(panel_label(dx + (min(xs) + max(xs)) / 2, low, "b", "column picture"))
    return out
