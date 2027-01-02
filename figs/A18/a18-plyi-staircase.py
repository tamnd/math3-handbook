"""A18, Chapter 8, fig:plyi-staircase. Every label box is computed and asserted clear of the lines, dots and other labels."""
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


N = 4
S = 0.6
# the staircase y_l = e_(r, s) with r + s = l + 1: e_11, e_12, e_22, e_23, e_33, e_34, e_44
STAIR = []
for i in range(1, N + 1):
    STAIR.append((i, i))
    if i < N:
        STAIR.append((i, i + 1))
assert len(STAIR) == 2 * N - 1
assert all(r + s == l + 1 for l, (r, s) in enumerate(STAIR, start=1))
# consecutive units chain: the column of y_l is the row of y_(l+1), so y_1 ... y_7 = e_14
assert all(STAIR[l][1] == STAIR[l + 1][0] for l in range(len(STAIR) - 1))


def centre(r, s):
    return ((s - 0.5) * S, -(r - 0.5) * S)


ALT = ("A four by four grid of cells. Seven cells are shaded: (1,1), (1,2), (2,2), (2,3), (3,3), (3,4) and (4,4). "
       "A path runs through their centers, right and down in turn, like a staircase from the upper left to the lower "
       "right corner. The cells carry the numbers 1 to 7 in the order of the path. The rows and columns are "
       "numbered 1 to 4.")

SIZE = (2.4, 2.2)


@figure("a18-plyi-staircase", size=SIZE, aspect="equal", alt=ALT)
def draw(c):
    e = 0.025
    for r in range(1, N + 1):
        for s in range(1, N + 1):
            x, y = (s - 1) * S, -(r - 1) * S
            fill = tz.tint("accent", 0.75) if (r, s) in STAIR else tz.tint("muted", 0.88)
            c.polygon([(x + e, y - e), (x + S - e, y - e), (x + S - e, y - S + e), (x + e, y - S + e)],
                      fill=fill, color=None)
    c.path([centre(r, s) for r, s in STAIR], color="accent", width=style.VECTOR)
    for l, (r, s) in enumerate(STAIR, start=1):
        c.point(centre(r, s), color="accent", r=1.4)
        # odd l: the path leaves to the right and comes from above, so the lower left is free;
        # even l: it comes from the left and leaves downward, so the upper right is free
        pos = "below left" if l % 2 == 1 else "above right"
        c.label(centre(r, s), str(l), pos=pos, gap=4.5, size="footnotesize")
    for i in range(1, N + 1):
        c.label(((i - 0.5) * S, 0.05), str(i), pos="above", gap=2, size="footnotesize", color="muted")
        c.label((-0.05, -(i - 0.5) * S), str(i), pos="left", gap=2, size="footnotesize", color="muted")
    check_labels(c, SIZE)
