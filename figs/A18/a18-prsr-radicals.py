"""A18, Chapter 3, fig:prsr-radicals. The chain Nil_* <= Nil^* <= J in three rings, as proved in Section 3.6. Every label box is computed and asserted clear of the lines, dots and other labels."""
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


def mid(p, q):
    return ((p[0] + q[0]) / 2, (p[1] + q[1]) / 2)


# The three rows of the figure, as proved in Section 3.6: for a left Artinian ring the three radicals agree; for the
# ring of words of ex:prsr-ruler, Nil_* = 0 and Nil^* = J = I; for Z_(p), Nil_* = Nil^* = 0 and J = pZ_(p).
# Each row is a list of classes of equal radicals, from small to large.
ROWS = [
    ("left Artinian", [[r"\operatorname{Nil}_*", r"\operatorname{Nil}^*", "J"]], [None]),
    ("ring of words", [[r"\operatorname{Nil}_*"], [r"\operatorname{Nil}^*", "J"]], ["0", "I"]),
    (r"\mathbb{Z}_{(p)}", [[r"\operatorname{Nil}_*", r"\operatorname{Nil}^*"], ["J"]], ["0", r"p\mathbb{Z}_{(p)}"]),
]
for _, classes, vals in ROWS:
    assert sum(len(k) for k in classes) == 3 and len(vals) == len(classes)

ALT = ("Three rows. Row one, left Artinian: one dot, labelled Nil lower star equals Nil upper star equals J. Row two, "
       "ring of words: a dot labelled Nil lower star equals 0, an arrow, and a dot labelled Nil upper star equals J "
       "equals I. Row three, Z localised at p: a dot labelled Nil lower star equals Nil upper star equals 0, an "
       "arrow, and a dot labelled J equals p Z localised at p. Each arrow is a strict inclusion.")

SIZE = (4.8, 1.9)


@figure("a18-prsr-radicals", size=SIZE, aspect="equal", alt=ALT)
def draw(c):
    X0, X1, DY = 2.0, 4.3, 0.6
    for r, (name, classes, vals) in enumerate(ROWS):
        y = -r * DY
        c.label((0.0, y), name, pos="right", gap=0, size="footnotesize", math=name.startswith("\\"))
        xs = [X0] if len(classes) == 1 else [X0, X1]
        for x, k, v in zip(xs, classes, vals):
            c.point((x, y), None, r=1.7, color="accent")
            text = " = ".join(k + ([v] if v else []))
            c.label((x, y), text, pos="above", gap=3, size="scriptsize")
        if len(xs) == 2:
            c.arrow((X0 + 0.12, y), (X1 - 0.12, y), color="muted")
    check_labels(c, SIZE)
