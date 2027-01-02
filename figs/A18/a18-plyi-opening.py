"""A18, Chapter 8, fig:plyi-opening. Every label box is computed and asserted clear of the lines, dots and other labels."""
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from mhb.figlib import figure, style  # noqa: E402
from mhb.figlib import tikz as tz  # noqa: E402

import numpy as np  # noqa: E402

TOL = 0.04   # cm: the least clear space between a label and a line, a dot or another label


def check_labels(c, size):
    """Compute the box of every label at the scale of the printed figure, as the canvas places it, and assert that
    no box comes within TOL of a drawn line, of a dot, or of another label box. Every label has a fixed place."""
    sx, sy = c.scale_for(*size)
    items = c.all_items()
    x0, _, y0, _ = c.bbox(items)

    def T(p):
        return np.array([(p[0] - x0) * sx, (p[1] - y0) * sy])

    segs, dots, boxes = [], [], []
    for it in items:
        if it["kind"] == "path" and it["color"] is not None:
            pts = [T(p) for p in it["pts"]]
            segs += list(zip(pts[:-1], pts[1:]))
            if it["closed"]:
                segs.append((pts[-1], pts[0]))
        elif it["kind"] == "dot":
            dots.append((T(it["p"]), it["r"] * tz.PT))
        elif it["kind"] == "label":
            assert it["pos"] != "auto", it["text"]
            w, h = it["box"] or tz.text_size(it["text"], it["size"])
            dx, dy = tz._dir(it["pos"])
            boxes.append((it["text"], tz._label_box(T(it["p"]), dx, dy, it["gap"] * tz.PT, w, h)))
    for text, b in boxes:
        for s, e in segs:
            assert tz._seg_box_dist(s, e, b) > TOL, ("a label touches a line", text)
        for q, r in dots:
            dx = max(b[0] - q[0], 0, q[0] - b[2])
            dy = max(b[1] - q[1], 0, q[1] - b[3])
            assert np.hypot(dx, dy) > r + TOL, ("a label touches a dot", text)
    for i, (t1, b1) in enumerate(boxes):
        for t2, b2 in boxes[i + 1:]:
            assert not tz._boxes_meet(b1, b2, TOL), ("two labels touch", t1, t2)
    return len(boxes), len(segs), len(dots)


def mul(a, b):
    return [[sum(a[i][l] * b[l][j] for l in range(2)) for j in range(2)] for i in range(2)]


def sub(a, b):
    return [[a[i][j] - b[i][j] for j in range(2)] for i in range(2)]


A = [[1, 2], [3, 4]]
B = [[0, 1], [1, 0]]
C = sub(mul(A, B), mul(B, A))
C2 = mul(C, C)
assert C == [[-1, -3], [3, 1]] and C2 == [[-8, 0], [0, -8]]
assert C[0][0] + C[1][1] == 0 and C[0][0] * C[1][1] - C[0][1] * C[1][0] == 8

MATS = [(A, "a"), (B, "b"), (C, r"c = ab - ba"), (C2, r"c^2 = -8I")]
S = 0.42      # side of a cell
GAP = 0.75    # space between two matrices

ALT = ("Four two by two grids of numbers in a row. The first is a, with rows 1, 2 and 3, 4. The second is b, with "
       "rows 0, 1 and 1, 0. An arrow leads to the third, c equal to ab minus ba, with rows minus 1, minus 3 and 3, "
       "1. A second arrow leads to the fourth, c squared, with rows minus 8, 0 and 0, minus 8, which is minus 8 "
       "times the identity.")

SIZE = (4.6, 1.3)


def fmt(v):
    return str(v) if v >= 0 else "-%d" % -v


@figure("a18-plyi-opening", size=SIZE, aspect="equal", alt=ALT)
def draw(c):
    e = 0.025
    for k, (m, name) in enumerate(MATS):
        x0 = k * (2 * S + GAP)
        for i in range(2):
            for j in range(2):
                x, y = x0 + j * S, -i * S
                shade = tz.tint("accent", 0.8) if k == 3 and i == j else tz.tint("muted", 0.8)
                c.polygon([(x + e, y - e), (x + S - e, y - e), (x + S - e, y - S + e), (x + e, y - S + e)],
                          fill=shade, color=None)
                c.label((x + S / 2, y - S / 2), fmt(m[i][j]), pos="center", gap=0, size="footnotesize")
        c.label((x0 + S, -2 * S), name, pos="below", gap=4, size="footnotesize")
        if k >= 2:
            xa = x0 - GAP + 0.12
            c.arrow((xa, -S), (x0 - 0.12, -S), color="ink", width=style.VECTOR)
    check_labels(c, SIZE)
