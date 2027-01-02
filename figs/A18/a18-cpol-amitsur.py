"""A18, Chapter 9, fig:cpol-amitsur. Every label box is computed and asserted clear of the lines, dots and other labels."""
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


def short(p, q, g):
    """The segment from p to q, shortened by g at both ends."""
    p, q = np.asarray(p, float), np.asarray(q, float)
    d = (q - p) / np.linalg.norm(q - p)
    return p + g * d, q - g * d



H = 0.2       # half height of a box
COL = [0.0, 2.6, 5.0]
ROWS = [0.8, 0.0, -0.8]
BOXES = [((COL[0], 0.0), 1.05, r"f = a_0 + a_1 t + a_2 t^2")]
BOXES += [((COL[1], y), 0.5, t) for y, t in zip(ROWS, [r"a_0", r"a_1 t", r"a_2 t^2"])]
BOXES += [((COL[2], y), 0.75, t) for y, t in zip(ROWS, [r"a_0", r"a_1 (t + 1)", r"a_2 (t + 1)^2"])]
for i, ((p, w, _)) in enumerate(BOXES):
    for (q, v, _) in BOXES[i + 1:]:
        assert abs(p[0] - q[0]) > w + v + 0.3 or abs(p[1] - q[1]) > 2 * H + 0.2, (p, q)

ALT = ("Seven boxes in three columns. On the left, one box f equal to a 0 plus a 1 t plus a 2 t squared, in J of S. "
       "Three arrows, under the words t maps to c t, lead to three boxes a 0, a 1 t and a 2 t squared. From each of "
       "them an arrow, under the words t maps to t plus 1, leads to the box a 0, a 1 times t plus 1, or a 2 times t "
       "plus 1 squared.")

SIZE = (4.9, 1.6)


@figure("a18-cpol-amitsur", size=SIZE, aspect="equal", alt=ALT)
def draw(c):
    for k, ((x, y), w, text) in enumerate(BOXES):
        c.rounded_rect(x - w, y - H, x + w, y + H, 0.06, color="accent" if k == 0 else "ink", width=style.VECTOR)
        c.label((x, y), text, pos="center", gap=0, size="footnotesize")
    (x0, _), w0, _ = BOXES[0]
    for y, (_, w1, _) in zip(ROWS, BOXES[1:4]):
        p, q = short((x0 + w0, 0.0), (COL[1] - w1, y), 0.05)
        c.arrow(p, q, color="muted")
    for y, (_, w1, _), (_, w2, _) in zip(ROWS, BOXES[1:4], BOXES[4:7]):
        p, q = short((COL[1] + w1, y), (COL[2] - w2, y), 0.05)
        c.arrow(p, q, color="muted")
    c.label(((x0 + w0 + COL[1] - 0.5) / 2, ROWS[0] + H), r"t \mapsto c t", pos="above", gap=3, size="footnotesize")
    c.label(((COL[1] + 0.5 + COL[2] - 0.75) / 2, ROWS[0] + H), r"t \mapsto t + 1", pos="above", gap=3,
            size="footnotesize")
    c.label((x0, -H), r"\text{in } J(S)", pos="below", gap=3, size="footnotesize")
    check_labels(c, SIZE)
