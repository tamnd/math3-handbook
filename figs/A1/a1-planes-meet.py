"""A1, Chapter 2, fig:planes-meet.

Three planes in space. (a) x + y + z = 6, 2x + y - z = 1, x - y + 2z = 5 meet in the one point
(1, 2, 3). (b) z = 3, x = 1 and x + z = 4 all contain the line x = 1, z = 3. (c) With x + z = 5 in
place of x + z = 4, each pair of planes meets in a line, the three lines are parallel, and no point
lies on all three. The meeting set is drawn in the accent; the program finds it from the rank of the
coefficient matrix and of the augmented matrix."""

import os
import sys
from fractions import Fraction

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _c2 import CONSTR, CURVE, VECTOR, View, box_edges, f, line_in_box, meet_line, panel_label, plane_in_box, solve3  # noqa: E402

CASES = [
    ("a", "one point", [(1, 1, 1, 6), (2, 1, -1, 1), (1, -1, 2, 5)]),
    ("b", "one line", [(0, 0, 1, 3), (1, 0, 0, 1), (1, 0, 1, 4)]),
    ("c", "no point", [(0, 0, 1, 3), (1, 0, 0, 1), (1, 0, 1, 5)]),
]
LO, HI = (-1.0, 0.0, 1.0), (3.0, 4.0, 5.0)
FILLS = ["accent!14", "muted!20", "ink!7"]
EDGES = ["accent!60", "muted", "ink!60"]
V = View(azimuth=32, elevation=20, scale=0.55)


def rank(rows):
    m = [[Fraction(x) for x in r] for r in rows]
    r = 0
    for c in range(len(m[0])):
        p = next((i for i in range(r, len(m)) if m[i][c] != 0), None)
        if p is None:
            continue
        m[r], m[p] = m[p], m[r]
        for i in range(len(m)):
            if i != r:
                m[i] = [a - m[i][c] / m[r][c] * b for a, b in zip(m[i], m[r])]
        r += 1
    return r


def panel(rows, dx):
    def P(p):
        a = V(p)
        return f"({f(a[0] + dx)},{f(a[1])})"
    out = []
    for p, q in box_edges(LO, HI):
        out.append(f"\\draw[muted!50, {CONSTR}] {P(p)} -- {P(q)};")
    polys = []
    for k, r in enumerate(rows):
        poly = plane_in_box(r[:3], r[3], LO, HI)
        c = tuple(sum(p[i] for p in poly) / len(poly) for i in range(3))
        polys.append((V.depth(c), k, poly))
    for _, k, poly in sorted(polys):
        out.append(f"\\filldraw[fill={FILLS[k]}, fill opacity=0.8, draw={EDGES[k]}, {CONSTR}] "
                   + " -- ".join(P(p) for p in poly) + " -- cycle;")
    ra, rb = rank([r[:3] for r in rows]), rank(rows)
    if ra == 3:                                   # one point: the pair lines in grey, the point in the accent
        for i in range(3):
            for j in range(i + 1, 3):
                p0, v = meet_line(rows[i][:3], rows[i][3], rows[j][:3], rows[j][3])
                a, b = line_in_box(p0, v, LO, HI)
                out.append(f"\\draw[ink!60, {VECTOR}] {P(a)} -- {P(b)};")
        x = solve3([list(r) for r in rows])
        out.append(f"\\fill[accent] {P(x)} circle (2.8pt);")
    elif ra == rb == 2:                           # one line common to all three
        p0, v = meet_line(rows[0][:3], rows[0][3], rows[1][:3], rows[1][3])
        a, b = line_in_box(p0, v, LO, HI)
        out.append(f"\\draw[accent, {CURVE}] {P(a)} -- {P(b)};")
    else:                                         # no common point: the three pair lines, all parallel
        for i in range(3):
            for j in range(i + 1, 3):
                p0, v = meet_line(rows[i][:3], rows[i][3], rows[j][:3], rows[j][3])
                a, b = line_in_box(p0, v, LO, HI)
                out.append(f"\\draw[ink, {VECTOR}] {P(a)} -- {P(b)};")
    return out


def tikz() -> str:
    out = []
    corners = [(x, y, z) for x in (LO[0], HI[0]) for y in (LO[1], HI[1]) for z in (LO[2], HI[2])]
    low = min(V(p)[1] for p in corners)
    mid = V(tuple((a + b) / 2 for a, b in zip(LO, HI)))[0]
    for k, (letter, words, rows) in enumerate(CASES):
        dx = 5.0 * k
        out += panel(rows, dx)
        out.append(panel_label(dx + mid, low - 0.2, letter, words))
    return "\n".join(out)
