"""A18, Chapter 5, fig:prmt-density. Every label box is computed and asserted clear of the lines, dots and other labels."""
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


# A picture in space, projected: W' is a line through 0, W = W' + wD is a plane, and v is outside W. Check that
# the three directions are independent, so v does not lie in W.
WP = np.array([1.0, 0.0, 0.0])
WV = np.array([0.3, 1.0, 0.0])
VV = np.array([0.5, 0.4, 1.0])
assert abs(np.linalg.det(np.array([WP, WV, VV]))) > 0.5
PROJ = np.array([[1.0, 0.45, 0.0], [0.0, 0.35, 1.0]])


def P(v):
    q = PROJ @ np.asarray(v, float)
    return (q[0], q[1])


ALT = ("A plane W drawn in perspective, with a line W prime through the origin inside it. The vector w lies in W "
       "and not on W prime. The vector v leaves the plane. A dashed arrow from w to v carries the rule r w goes to "
       "r v. Beside the picture: I equals Ann of W prime, and I w equals V.")

SIZE = (4.6, 2.2)


@figure("a18-prmt-density", size=SIZE, aspect="equal", alt=ALT)
def draw(c):
    corners = [P(a * WP + b * WV) for a, b in ((-1.3, -0.4), (1.6, -0.4), (1.6, 1.5), (-1.3, 1.5))]
    c.polygon(corners, fill=tz.tint("accent", 0.88), color="muted", width=style.AXIS)
    c.path([P(-1.6 * WP), P(1.9 * WP)], color="ink", width=style.VECTOR)
    o = P(np.zeros(3))
    w = P(1.0 * WV)
    v = P(1.6 * VV)
    c.path([o, w], color="accent", width=style.VECTOR, arrow="->")
    c.path([o, v], color="ink", width=style.VECTOR, arrow="->")
    c.path([(w[0], w[1] + 0.12), (v[0] - 0.06, v[1] - 0.12)], color="muted", width=style.AXIS, dash="dashed",
           arrow="->")
    c.label(P(1.9 * WP), "W'", pos="right", gap=4, size="footnotesize")
    c.label(corners[2], "W", pos="right", gap=4, size="footnotesize")
    c.label(w, "w", pos="right", gap=4, size="footnotesize", color="accent")
    c.label(v, "v", pos="above", gap=4, size="footnotesize", color="ink")
    c.label(((w[0] + v[0]) / 2 + 0.1, (w[1] + v[1]) / 2), r"rw \mapsto rv", pos="right", gap=6, size="footnotesize")
    c.label((3.4, 0.9), r"I = \operatorname{Ann}(W')", pos="right", gap=2, size="footnotesize")
    c.label((3.4, 0.5), r"Iw = V", pos="right", gap=2, size="footnotesize")
    check_labels(c, SIZE)
