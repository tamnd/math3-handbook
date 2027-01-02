"""A18, Chapter 9, fig:cpol-posner. Every label box is computed and asserted clear of the lines, dots and other labels."""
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
# name: (center, half width, text)
BOXES = {
    "R": ((0.0, 1.3), 0.6, r"R \ [B]"),
    "Q": ((3.2, 1.3), 0.95, r"Q \ [M_2(k(s))]"),
    "Z": ((0.0, 0.0), 0.6, r"Z \ [k[s]]"),
    "F": ((3.2, 0.0), 0.95, r"F \ [k(s)]"),
}

ALT = ("Four boxes in a square. At the top left R, with B in brackets; at the top right Q, with the 2 by 2 matrices "
       "over the field k of s in brackets. At the bottom left Z, with the polynomial ring k s in brackets; at the "
       "bottom right F, with the field k of s in brackets. An arrow marked center goes up from Z to R, and an arrow "
       "marked dimension of Q over F equal to n squared, with n equal to 2 in brackets, goes up from F to Q. Arrows "
       "marked invert the nonzero elements of Z go from R to Q and from Z to F.")

SIZE = (4.4, 1.7)


def side(name, s):
    (x, y), w, _ = BOXES[name]
    return {"l": (x - w, y), "r": (x + w, y), "t": (x, y + H), "b": (x, y - H)}[s]


@figure("a18-cpol-posner", size=SIZE, aspect="equal", alt=ALT)
def draw(c):
    for name, ((x, y), w, text) in BOXES.items():
        c.rounded_rect(x - w, y - H, x + w, y + H, 0.06, color="accent" if name == "Q" else "ink",
                       width=style.VECTOR)
        c.label((x, y), text, pos="center", gap=0, size="footnotesize")
    g = 0.05
    c.arrow(*short(side("Z", "t"), side("R", "b"), g), color="muted")
    c.arrow(*short(side("F", "t"), side("Q", "b"), g), color="muted")
    c.arrow(*short(side("R", "r"), side("Q", "l"), g), color="muted")
    c.arrow(*short(side("Z", "r"), side("F", "l"), g), color="muted")
    c.label((1.4, 1.3), r"\text{invert } Z \setminus \{0\}", pos="above", gap=4, size="footnotesize")
    c.label((1.4, 0.0), r"\text{invert } Z \setminus \{0\}", pos="below", gap=4, size="footnotesize")
    c.label((0.0, 0.65), r"\text{center}", pos="left", gap=5, size="footnotesize")
    c.label((3.2, 0.65), r"\dim_F Q = n^2 \ [n = 2]", pos="right", gap=5, size="footnotesize")
    check_labels(c, SIZE)
