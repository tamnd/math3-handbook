"""A18, Chapter 9, fig:cpol-rowen. Every label box is computed and asserted clear of the lines, dots and other labels."""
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



N = 3                  # the size n of the proof
DY = 0.55              # space between two rows
# the primitive ideals P of the picture, as (n_P, place in the row, whether I[t] is not inside P)
DOTS = [(1, 0.5, True), (1, 1.5, True), (1, 2.5, False),
        (2, 1.0, True), (2, 2.0, False), (2, 3.0, True),
        (3, 0.5, True), (3, 1.8, False), (3, 2.8, True),
        (4, 1.2, False), (4, 2.4, False)]
assert max(m for m, _, f in DOTS if f) == N
assert any(m > N for m, _, f in DOTS)


def Y(m):
    return (m - 1) * DY


ALT = ("Four horizontal rows of dots, marked n P equal to 1, 2, 3 and 4 from the bottom; the row 3 is marked n P equal "
       "to 3 equal to n. The rows 1, 2 and 3 have filled and hollow dots; the row 4 has only hollow dots. A bracket "
       "at the right of the rows 1 and 2 says G n vanishes, and a label at the right of the row 3 says G n is "
       "central.")

SIZE = (4.6, 1.7)


@figure("a18-cpol-rowen", size=SIZE, aspect="equal", alt=ALT)
def draw(c):
    for m in range(1, 5):
        c.segment((0.0, Y(m)), (3.5, Y(m)), color="accent" if m == N else "muted", width=style.CONSTR)
        text = r"n_P = %d = n" % m if m == N else r"n_P = %d" % m
        c.label((0.0, Y(m)), text, pos="left", gap=5, size="footnotesize")
    for m, x, filled in DOTS:
        c.point((x, Y(m)), color="ink", hollow=not filled, r=2.0)
    xb = 3.75
    c.path([(xb - 0.08, Y(1) - 0.1), (xb, Y(1) - 0.1), (xb, Y(2) + 0.1), (xb - 0.08, Y(2) + 0.1)], color="ink",
           width=style.CTRL)
    c.label((xb, (Y(1) + Y(2)) / 2), r"G_n \text{ vanishes}", pos="right", gap=4, size="footnotesize")
    c.label((3.5, Y(N)), r"G_n \text{ central}", pos="right", gap=8, size="footnotesize")
    check_labels(c, SIZE)
