"""A18, Chapter 5, fig:prmt-opening. Every label box is computed and asserted clear of the lines, dots and other labels."""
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


# The operator a = x + (1 - x^2) d + (x^3/2 - x) d^2 of A_1(Q). Polynomials are coefficient lists, lowest first.
def apply_op(ops, f):
    out = np.zeros(8)
    g = np.array(f, float)
    for p in ops:
        prod = np.convolve(p, g)
        out[:len(prod)] += prod
        g = np.polyder(g[::-1])[::-1] if len(g) > 1 else np.zeros(1)
    return out


OPS = [np.array([0, 1.0]), np.array([1, 0, -1.0]), np.array([0, -1, 0, 0.5])]
INPUTS = ([1.0], [0, 1.0], [0, 0, 1.0])
WANT = ([0, 1.0], [1.0], [0.0])
for f, w in zip(INPUTS, WANT):
    got = apply_op(OPS, f)
    ww = np.zeros(8)
    ww[:len(w)] = w
    assert np.allclose(got, ww), (f, got)

ALT = ("Three arrows from left to right, all labelled by the operator a: from 1 to x, from x to 1, and from x squared "
       "to 0. Above them the formula a equals x plus (1 minus x squared) d plus (one half x cubed minus x) d squared.")

SIZE = (4.6, 1.9)


@figure("a18-prmt-opening", size=SIZE, aspect="equal", alt=ALT)
def draw(c):
    rows = [(r"1", r"x"), (r"x", r"1"), (r"x^2", r"0")]
    for i, (a, b) in enumerate(rows):
        y = 1.2 - 0.6 * i
        c.label((0.0, y), a, pos="center")
        c.label((3.0, y), b, pos="center", color="accent")
        c.path([(0.45, y), (2.55, y)], color="muted", width=style.VECTOR, arrow="->")
        c.label((1.5, y), "a", pos="above", gap=2, size="footnotesize")
    c.label((1.5, 1.85), r"a = x + (1 - x^2)\,\partial + (\tfrac12 x^3 - x)\,\partial^2", pos="center",
            size="footnotesize")
    check_labels(c, SIZE)
