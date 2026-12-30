"""A18, Chapter 3, fig:prsr-msystem. The m-system a_{k+1} = a_k r_k a_k in the proof of thm:prsr-prime-radical. Every label box is computed and asserted clear of the lines, dots and other labels."""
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


# The m-system a_0, a_1, ... with a_{k+1} = a_k r_k a_k. Check in M_2(Z/2) with a_0 = E_11 + E_12 and r_k = 1:
# a_{k+1} = a_k^2 = a_k, so a later term lies in a_k R and in R a_k.
a = np.array([[1, 1], [0, 0]])
nxt = (a @ a) % 2
assert (nxt == a).all()

ALT = ("A row of four boxes a 0, a 1, a 2, a 3, then dots, inside a large frame labelled R minus I. Each arrow from "
       "a k to a k plus 1 is labelled a k r k a k. Under the row the line: a k plus 1 lies in a k R and in R a k.")

SIZE = (4.8, 1.6)


@figure("a18-prsr-msystem", size=SIZE, aspect="equal", alt=ALT)
def draw(c):
    DX, W, H = 1.35, 0.25, 0.2
    for k in range(4):
        x = k * DX
        c.rounded_rect(x - W, -H, x + W, H, 0.06, color="ink", width=style.VECTOR)
        c.label((x, 0.0), f"a_{k}", pos="center")
        if k < 3:
            s, e = (x + W + 0.06, 0.0), (x + DX - W - 0.06, 0.0)
            c.arrow(s, e, color="accent")
            c.label(mid(s, e), f"a_{k} r_{k} a_{k}", pos="above", gap=3, size="footnotesize")
    c.label((3 * DX + W, 0.0), r"\cdots", pos="right", gap=6)
    c.rounded_rect(-0.55, -0.95, 3 * DX + 0.9, 0.85, 0.12, color="muted", width=style.VECTOR)
    c.label((-0.55, 0.85), r"R \setminus I", pos="above right", gap=2, size="footnotesize", color="muted")
    c.label((1.5 * DX, -0.6), r"a_{k+1} \in a_k R \cap R a_k", pos="center", size="footnotesize")
    check_labels(c, SIZE)
