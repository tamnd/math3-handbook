"""A18, Chapter 7, fig:skpl-lattice. The word y x x y x y as a lattice path; its inversions are the shaded boxes. Every label box is computed and asserted clear of the lines, dots and other labels."""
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


# The word w = y x x y x y. Its inversions are the pairs with a y before an x.
W = "yxxyxy"
INV = sum(1 for a in range(len(W)) for b in range(a + 1, len(W)) if W[a] == "y" and W[b] == "x")
assert INV == 4
# The path: x is a step to the right, y a step up. Over the column of the k-th x it has the height of the number of
# y before that x, and these heights count the boxes between w and the path x^3 y^3.
pts, heights = [(0, 0)], []
for ch in W:
    i, j = pts[-1]
    if ch == "x":
        heights.append(j)
    pts.append((i + 1, j) if ch == "x" else (i, j + 1))
assert pts[-1] == (3, 3) and heights == [1, 1, 2] and sum(heights) == INV
# The same count from the product rule (x^a y^b)(x^c y^d) = q^(bc) x^(a+c) y^(b+d), letter by letter.
a = b = e = 0
for ch in W:
    c_, d_ = (1, 0) if ch == "x" else (0, 1)
    e += b * c_
    a, b = a + c_, b + d_
assert (a, b, e) == (3, 3, 4)

ALT = ("A three by three grid of unit squares. A thick path goes from the lower left corner to the upper right corner "
       "by the steps up, right, right, up, right, up. A dashed path goes right along the bottom and then up the right "
       "side. The four squares between the two paths are shaded. Below: w equals y x x y x y equals q to the 4 times "
       "x cubed y cubed.")

SIZE = (3.0, 2.6)
U = 0.6


@figure("a18-skpl-lattice", size=SIZE, aspect="equal", alt=ALT)
def draw(c):
    for i, h in enumerate(heights):
        for j in range(h):
            c.region([(U * i, U * j), (U * (i + 1), U * j), (U * (i + 1), U * (j + 1)), (U * i, U * (j + 1))],
                     color="accent")
    c.grid(0, 3 * U, 0, 3 * U, step=U, color="light")
    c.path([(0, 0), (3 * U, 0), (3 * U, 3 * U)], color="muted", width=style.VECTOR, dash="dashed")
    c.curve([(U * i, U * j) for i, j in pts])
    c.label((0, 0), "(0, 0)", pos="below left", gap=3, size="footnotesize")
    c.label((3 * U, 3 * U), "(3, 3)", pos="above right", gap=3, size="footnotesize")
    c.label((0, 0.5 * U), "w", pos="left", gap=4)
    c.label((1.5 * U, 0), "x^3 y^3", pos="below", gap=4, size="footnotesize")
    c.label((1.5 * U, -0.75 * U), r"w = y x x y x y = q^4 x^3 y^3", pos="below", gap=2, size="footnotesize")
    check_labels(c, SIZE)
