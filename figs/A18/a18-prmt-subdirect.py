"""A18, Chapter 5, fig:prmt-subdirect. Every label box is computed and asserted clear of the lines, dots and other labels."""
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


# The integers 0..29 by their residues mod 2 (columns) and mod 3 (rows). Each of the 6 cells gets 5 integers, and
# two integers share a cell exactly when they differ by a multiple of 6.
CELLS = {(c2, r3): [n for n in range(30) if n % 2 == c2 and n % 3 == r3] for c2 in range(2) for r3 in range(3)}
assert all(len(v) == 5 for v in CELLS.values())
assert all(all((b - a) % 6 == 0 for a in v for b in v) for v in CELLS.values())

ALT = ("A table with two columns, headed 0 and 1 for n mod 2, and three rows, headed 0, 1 and 2 for n mod 3. Each "
       "cell lists five of the integers 0 to 29, for example the cell of 0 and 0 holds 0, 6, 12, 18 and 24.")

SIZE = (4.6, 2.0)
W, H = 2.0, 0.55


@figure("a18-prmt-subdirect", size=SIZE, aspect="equal", alt=ALT)
def draw(c):
    for i in range(3):
        c.path([(0, -H * i), (2 * W, -H * i)], color="muted", width=style.AXIS)
    for j in range(3):
        c.path([(W * j, 0), (W * j, -2 * H)], color="muted", width=style.AXIS)
    c.path([(0, -2 * H), (0, -3 * H), (2 * W, -3 * H), (2 * W, -2 * H)], color="muted", width=style.AXIS)
    c.path([(W, -2 * H), (W, -3 * H)], color="muted", width=style.AXIS)
    for (c2, r3), ns in CELLS.items():
        p = (W * c2 + W / 2, -H * r3 - H / 2)
        c.label(p, ", ".join(str(n) for n in ns), pos="center", size="footnotesize")
    for c2 in range(2):
        c.label((W * c2 + W / 2, 0.0), str(c2), pos="above", gap=3, size="footnotesize", color="accent")
    for r3 in range(3):
        c.label((0.0, -H * r3 - H / 2), str(r3), pos="left", gap=4, size="footnotesize", color="accent")
    c.label((W, 0.3), r"n \bmod 2", pos="above", gap=2, size="footnotesize")
    c.label((-0.35, -1.5 * H), r"n \bmod 3", pos="left", gap=4, size="footnotesize")
    check_labels(c, SIZE)
