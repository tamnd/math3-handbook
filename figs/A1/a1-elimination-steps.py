"""A1, Chapter 2, fig:elimination-steps.

The three planes of x + y + z = 6, 2x + y - z = 1, x - y + 2z = 5 after each step of elimination.
(a) The system. (b) After R2 -> R2 - 2R1 and R3 -> R3 - R1 the second and third planes contain the
direction of the x axis. (c) After R3 -> R3 - 2R2 the third plane is z = 3. The steps are computed
here in exact arithmetic; the program checks that each stage has the one solution (1, 2, 3) and draws
it in the accent, with the line where each pair of planes meets in grey."""

import os
import sys
from fractions import Fraction

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _c2 import CONSTR, VECTOR, View, box_edges, f, line_in_box, meet_line, panel_label, plane_in_box, solve3  # noqa: E402

START = [(1, 1, 1, 6), (2, 1, -1, 1), (1, -1, 2, 5)]
LO, HI = (-1.0, 0.0, 1.0), (3.0, 4.0, 5.0)
FILLS = ["accent!14", "muted!20", "ink!7"]
EDGES = ["accent!60", "muted", "ink!60"]
V = View(azimuth=32, elevation=20, scale=0.55)


def stages():
    """The augmented matrix after each column is cleared below its pivot."""
    m = [[Fraction(x) for x in r] for r in START]
    out = [[tuple(r) for r in m]]
    for col in range(2):
        for i in range(col + 1, 3):
            c = m[i][col] / m[col][col]
            m[i] = [a - c * b for a, b in zip(m[i], m[col])]
        out.append([tuple(r) for r in m])
    return out


STAGES = stages()
assert STAGES[1] == [(1, 1, 1, 6), (0, -1, -3, -11), (0, -2, 1, -1)]
assert STAGES[2] == [(1, 1, 1, 6), (0, -1, -3, -11), (0, 0, 7, 21)]
for s in STAGES:
    assert solve3([list(r) for r in s]) == (1, 2, 3)


def panel(rows, dx):
    def P(p):
        a = V(p)
        return f"({f(a[0] + dx)},{f(a[1])})"
    out = [f"\\draw[muted!50, {CONSTR}] {P(p)} -- {P(q)};" for p, q in box_edges(LO, HI)]
    rows = [tuple(float(x) for x in r) for r in rows]
    polys = []
    for k, r in enumerate(rows):
        poly = plane_in_box(r[:3], r[3], LO, HI)
        c = tuple(sum(p[i] for p in poly) / len(poly) for i in range(3))
        polys.append((V.depth(c), k, poly))
    for _, k, poly in sorted(polys):
        out.append(f"\\filldraw[fill={FILLS[k]}, fill opacity=0.8, draw={EDGES[k]}, {CONSTR}] "
                   + " -- ".join(P(p) for p in poly) + " -- cycle;")
    for i in range(3):
        for j in range(i + 1, 3):
            p0, v = meet_line(rows[i][:3], rows[i][3], rows[j][:3], rows[j][3])
            a, b = line_in_box(p0, v, LO, HI)
            out.append(f"\\draw[ink!60, {VECTOR}] {P(a)} -- {P(b)};")
    out.append(f"\\fill[accent] {P((1, 2, 3))} circle (2.8pt);")
    return out


def tikz() -> str:
    out = []
    corners = [(x, y, z) for x in (LO[0], HI[0]) for y in (LO[1], HI[1]) for z in (LO[2], HI[2])]
    low = min(V(p)[1] for p in corners)
    mid = V(tuple((a + b) / 2 for a, b in zip(LO, HI)))[0]
    words = ["the system", "column 1 cleared", "echelon form"]
    for k, rows in enumerate(STAGES):
        dx = 5.0 * k
        out += panel(rows, dx)
        out.append(panel_label(dx + mid, low - 0.2, "abc"[k], words[k]))
    return "\n".join(out)
