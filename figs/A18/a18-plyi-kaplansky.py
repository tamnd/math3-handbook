"""A18, Chapter 8, fig:plyi-kaplansky. Every label box is computed and asserted clear of the lines, dots and other labels."""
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


D = 12          # the degree of the identity
HALF = D // 2   # Kaplansky: 2 m r <= d with m = dim V_D and r^2 = dim_F D
PTS = [(m, r) for m in range(1, HALF + 1) for r in range(1, HALF + 1) if m * r <= HALF]
assert len(PTS) == 14   # 6 + 3 + 2 + 1 + 1 + 1
U = 0.5         # units per step on both axes
XM = 7.2        # end of the axes, in steps

ALT = ("Axes m and r, with ticks from 1 to 6. Dots mark the fourteen pairs of positive integers with m times r at "
       "most 6: six in the row r equal to 1, three in the row r equal to 2, two in the row r equal to 3, and one "
       "each in the rows 4, 5 and 6. The curve m r equal to d/2, here 6, passes through the outer dots (1, 6), (2, 3), (3, 2) "
       "and (6, 1).")

SIZE = (2.6, 2.4)


@figure("a18-plyi-kaplansky", size=SIZE, aspect="equal", alt=ALT)
def draw(c):
    c.arrow((0, 0), (XM * U, 0), color="muted", width=style.AXIS)
    c.arrow((0, 0), (0, XM * U), color="muted", width=style.AXIS)
    c.label((XM * U, 0), "m", pos="right", gap=3, size="footnotesize")
    c.label((0, XM * U), "r", pos="above", gap=3, size="footnotesize")
    for t in range(1, 7):
        c.path([(t * U, 0), (t * U, -0.06)], color="muted", width=style.AXIS)
        c.label((t * U, -0.06), str(t), pos="below", gap=2, size="footnotesize", color="muted")
        c.path([(0, t * U), (-0.06, t * U)], color="muted", width=style.AXIS)
        c.label((-0.06, t * U), str(t), pos="left", gap=2, size="footnotesize", color="muted")
    xs = np.linspace(HALF / 6.9, 6.9, 200)
    c.curve([(x * U, HALF / x * U) for x in xs], color="accent", width=style.CURVE)
    for n, r in PTS:
        c.point((n * U, r * U), color="ink", r=1.6)
    c.label((4.6 * U, HALF / 4.6 * U + 0.12), r"m r = d/2", pos="above right", gap=2, size="footnotesize",
            color="accent")
    check_labels(c, SIZE)
