"""A18, Chapter 5, fig:prmt-structure. Every label box is computed and asserted clear of the lines, dots and other labels."""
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


# An element of End_k(V) as a matrix with columns T e_1, T e_2, ... . The nested corners are the upper left m x m
# blocks for m = 1, ..., 4. T lies in R_{W_m} for m = 1, ..., 4, so column j <= 4 is zero below row j.
# Check that each corner contains the one before it, and that the zero cells are those that the four conditions give.
N = 6        # rows and columns drawn
S = 0.45     # side of a cell
CORNERS = [(m * S, -m * S) for m in range(1, 5)]
assert all(a[0] < b[0] and a[1] > b[1] for a, b in zip(CORNERS, CORNERS[1:]))

ZERO = {(i, j) for m in range(1, 5) for i in range(m, N) for j in range(m)}
assert ZERO == {(i, j) for i in range(N) for j in range(4) if i > j}

ALT = ("A six by six grid of cells, with dots to the right and below to show that it goes on. In the first four "
       "columns the cells below the diagonal hold a zero, and all other cells are shaded. Four nested "
       "squares outline the upper left corners of sizes 1, 2, 3 and 4. A dashed line runs from the lower right "
       "point of each square to the right edge of the grid, where it is labelled m equals 1, 2, 3 or 4.")

SIZE = (4.2, 2.6)


@figure("a18-prmt-structure", size=SIZE, aspect="equal", alt=ALT)
def draw(c):
    e = 0.03
    for i in range(N):
        for j in range(N):
            x, y = j * S, -i * S
            if (i, j) in ZERO:
                c.label((x + S / 2, y - S / 2), "0", pos="center", gap=0, size="footnotesize")
                continue
            c.polygon([(x + e, y - e), (x + S - e, y - e), (x + S - e, y - S + e), (x + e, y - S + e)],
                      fill=tz.tint("muted", 0.8), color=None)
    for m, (cx, cy) in enumerate(CORNERS, start=1):
        c.polygon([(0, 0), (cx, 0), (cx, cy), (0, cy)], color="accent", width=style.VECTOR)
        c.path([(cx, cy), (N * S + 0.1, cy)], color="muted", width=style.AXIS, dash="dashed")
        c.label((N * S + 0.1, cy), "m = %d" % m, pos="right", gap=3, size="footnotesize")
    c.label((N * S, -(N - 0.5) * S), r"\cdots", pos="right", gap=4, size="footnotesize")
    c.label((0.5 * S, -N * S), r"\vdots", pos="below", gap=3, size="footnotesize")
    check_labels(c, SIZE)
