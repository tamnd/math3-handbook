"""A18, Chapter 8, fig:plyi-exterior. Every label box is computed and asserted clear of the lines, dots and other labels."""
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


SIGMA = [3, 1, 4, 2]   # the term a_3 a_1 a_4 a_2 e_3 e_1 e_4 e_2 of a^4
INV = sum(1 for i in range(4) for j in range(i + 1, 4) if SIGMA[i] > SIGMA[j])
assert INV == 3
W, H, DX, Y1 = 0.62, 0.36, 0.95, 1.5   # box width and height, step, height of the upper row

ALT = ("Two rows of four boxes. The upper row holds e 3, e 1, e 4, e 2, in the order of one term of a to the "
       "fourth, with the coefficients a 3, a 1, a 4, a 2 above it. The lower row holds e 1, e 2, e 3, e 4. Lines join "
       "the boxes with the same index; they cross three times. On the right: the sign of sigma is minus 1 to the "
       "third, which is minus 1.")

SIZE = (4.3, 1.7)


def box(c, x, y, text):
    c.polygon([(x - W / 2, y - H / 2), (x + W / 2, y - H / 2), (x + W / 2, y + H / 2), (x - W / 2, y + H / 2)],
              color="ink", width=style.AXIS)
    c.label((x, y), text, pos="center", gap=0, size="footnotesize")


@figure("a18-plyi-exterior", size=SIZE, aspect="equal", alt=ALT)
def draw(c):
    for k, s in enumerate(SIGMA):
        box(c, k * DX, Y1, "e_{%d}" % s)
        c.label((k * DX, Y1 + H / 2), "a_{%d}" % s, pos="above", gap=3, size="footnotesize", color="muted")
        c.path([(k * DX, Y1 - H / 2), ((s - 1) * DX, H / 2)], color="accent", width=style.VECTOR)
    for k in range(4):
        box(c, k * DX, 0, "e_{%d}" % (k + 1))
    c.label((3 * DX + W / 2 + 0.15, Y1 / 2), r"\operatorname{sgn} \sigma = (-1)^{3} = -1", pos="right", gap=3,
            size="footnotesize")
    c.label((3 * DX + W / 2 + 0.15, Y1), r"\sigma(1), \dots, \sigma(4) = 3, 1, 4, 2", pos="right", gap=3, size="footnotesize")
    check_labels(c, SIZE)
