"""A18, Chapter 5, fig:prmt-resolvents. Every label box is computed and asserted clear of the lines, dots and other labels."""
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


# For a^3 = 0 the element u_l = 1 + l a + l^2 a^2 has coordinates (l, l^2) in the basis 1, a, a^2. The vertical
# axis is drawn at half scale. Check the relation u_{-1} - 3 u_0 + 3 u_1 - u_2 = 0 in all three coordinates.
LAM = [-1, 0, 1, 2]
CO = [1, -3, 3, -1]
U = np.array([[1, l, l * l] for l in LAM], float)
assert np.allclose(np.array(CO, float) @ U, 0)
YS = 0.5

ALT = ("A parabola in a plane with axes labelled a and a squared, the vertical axis at half scale. Four dots on it "
       "at lambda equal to minus 1, 0, 1 and 2, labelled u minus 1 with weight 1, u 0 with weight minus 3, u 1 with "
       "weight 3 and u 2 with weight minus 1.")

SIZE = (3.8, 2.6)


@figure("a18-prmt-resolvents", size=SIZE, aspect="equal", alt=ALT)
def draw(c):
    c.path([(-1.7, 0), (2.7, 0)], color="muted", width=style.AXIS, arrow="->")
    c.path([(0, -0.3), (0, 2.6)], color="muted", width=style.AXIS, arrow="->")
    c.label((2.7, 0), "a", pos="right", gap=3, size="footnotesize")
    c.label((0, 2.6), "a^2", pos="above", gap=3, size="footnotesize")
    ls = np.linspace(-1.45, 2.25, 120)
    c.path([(l, YS * l * l) for l in ls], color="accent", width=style.CURVE)
    places = {-1: ("below left", r"1 \cdot u_{-1}"), 0: ("below right", r"-3 \cdot u_0"), 1: ("below right", r"3 \cdot u_1"),
              2: ("left", r"-1 \cdot u_2")}
    for l in LAM:
        p = (l, YS * l * l)
        c.point(p)
        pos, text = places[l]
        c.label(p, text, pos=pos, gap=5, size="footnotesize")
    check_labels(c, SIZE)
