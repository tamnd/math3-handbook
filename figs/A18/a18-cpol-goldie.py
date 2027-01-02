"""A18, Chapter 9, fig:cpol-goldie. Every label box is computed and asserted clear of the lines, dots and other labels."""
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
BOXES = {
    "A": ((0.0, 1.3), 1.35, r"R \text{ prime, left Goldie}"),
    "B": ((0.0, 0.0), 1.35, r"Q \cong M_r(D) \text{ simple Artinian}"),
    "C": ((4.4, 1.3), 1.35, r"R \text{ prime PI-algebra}"),
    "D": ((4.4, 0.0), 1.35, r"Q \text{ central simple over } F"),
}
assert BOXES["C"][0][0] - BOXES["A"][0][0] > BOXES["A"][1] + BOXES["C"][1] + 0.3

ALT = ("Two columns of two boxes. On the left, R prime and left Goldie, with an arrow marked Goldie, regular elements, "
       "down to Q isomorphic to M r of D, simple Artinian. On the right, R a prime PI-algebra, with an arrow "
       "marked Posner, central elements, down to Q central simple over F. A dashed line marked the same Q joins the "
       "two lower boxes.")

SIZE = (5.3, 1.45)


def side(name, s):
    (x, y), w, _ = BOXES[name]
    return {"l": (x - w, y), "r": (x + w, y), "t": (x, y + H), "b": (x, y - H)}[s]


@figure("a18-cpol-goldie", size=SIZE, aspect="equal", alt=ALT)
def draw(c):
    for name, ((x, y), w, text) in BOXES.items():
        c.rounded_rect(x - w, y - H, x + w, y + H, 0.06, color="accent" if name in "BD" else "ink",
                       width=style.VECTOR)
        c.label((x, y), text, pos="center", gap=0, size="footnotesize")
    g = 0.05
    c.arrow(*short(side("A", "b"), side("B", "t"), g), color="muted")
    c.arrow(*short(side("C", "b"), side("D", "t"), g), color="muted")
    c.label((0.0, 0.65), r"\text{Goldie: regular elements}", pos="left", gap=5, size="footnotesize")
    c.label((4.4, 0.65), r"\text{Posner: central elements}", pos="right", gap=5, size="footnotesize")
    c.segment(*short(side("B", "r"), side("D", "l"), g), color="accent", width=style.CTRL, dash="dashed")
    c.label((2.2, 0.0), r"\text{the same } Q", pos="above", gap=4, size="footnotesize")
    check_labels(c, SIZE)
