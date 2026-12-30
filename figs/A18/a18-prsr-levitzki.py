"""A18, Chapter 3, fig:prsr-levitzki. The proof of lem:prsr-utumi: c = (br)^{m-1} lies in bR, so l(b) lies in l(c), and the two are equal. Every label box is computed and asserted clear of the lines, dots and other labels."""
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


# The figure shows the logic of the proof of lem:prsr-utumi. Check the identity (br)c = (br)^m, with
# c = (br)^{m-1}, on br = E_12, which is nilpotent of index m = 2.
br = np.array([[0, 1], [0, 0]])
m = 2
cc = np.linalg.matrix_power(br, m - 1)
assert not (br @ cc).any() and (br @ cc == np.linalg.matrix_power(br, m)).all()

ALT = ("Top row: b and c equals b r to the power m minus 1, with an arrow from b to c labelled c in b R. Bottom row: "
       "two boxes, ell of b on the left and ell of c on the right, with the sign contained in between them and the "
       "word equal under it, since ell of b is maximal. A dot br sits in the box ell of c, because br times c is "
       "b r to the m, which is 0. A dashed arrow takes it to a dot br in the box ell of b.")

SIZE = (4.8, 2.2)


@figure("a18-prsr-levitzki", size=SIZE, aspect="equal", alt=ALT)
def draw(c):
    c.label((0.0, 1.5), "b", pos="center")
    c.label((3.0, 1.5), "c = (br)^{m-1}", pos="center")
    s, e = (0.25, 1.5), (2.15, 1.5)
    c.arrow(s, e, color="accent")
    c.label(mid(s, e), r"c \in bR", pos="above", gap=3, size="footnotesize")
    for x, name in ((0.0, r"\ell(b)"), (3.0, r"\ell(c)")):
        c.rounded_rect(x - 0.7, -0.15, x + 0.7, 0.8, 0.1, color="ink", width=style.VECTOR)
        c.label((x - 0.7, 0.8), name, pos="above right", gap=2, size="footnotesize")
    c.label((1.5, 0.3), r"\subseteq", pos="center")
    c.label((1.5, 0.3), r"\text{equal: }\ell(b)\text{ is maximal}", pos="below", gap=10, size="scriptsize")
    c.point((3.0, 0.3), r"br", pos="right", r=1.7)
    c.point((0.0, 0.3), r"br", pos="left", r=1.7)
    c.path([(2.85, 0.42), (1.5, 0.7), (0.15, 0.42)], color="accent", width=style.VECTOR, dash="dashed",
           arrow="->", smooth=True)
    check_labels(c, SIZE)
