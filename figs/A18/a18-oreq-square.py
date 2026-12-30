"""A18, Chapter 2, fig:oreq-square. The square s' r = r' s of the Ore condition; the edges with elements of S are thick. Checked on the instance r = d, s = x, s' = x^2, r' = x d - 1 in A_1. Every label box is computed and asserted clear of the lines, dots and other labels."""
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


from math import comb, factorial  # noqa: E402


def mul(P, Q):
    """The product in A_1 of normal forms {(a, b): coefficient} for x^a d^b."""
    out = {}
    for (a, b), u in P.items():
        for (c, e), v in Q.items():
            for j in range(min(b, c) + 1):
                key = (a + c - j, b + e - j)
                out[key] = out.get(key, 0) + u * v * factorial(j) * comb(b, j) * comb(c, j)
    return {k: v for k, v in out.items() if v}


# an instance of the square in A_1: r = d, s = x, s' = x^2, r' = x d - 1, and s' r = r' s
r, s, s1, r1 = {(0, 1): 1}, {(1, 0): 1}, {(2, 0): 1}, {(1, 1): 1, (0, 0): -1}
assert mul(s1, r) == mul(r1, s)

ALT = ("A square standing on a corner. From the left corner one edge goes up to the top corner, labelled r, and one "
       "goes down to the bottom corner, labelled s. From the top corner an edge goes to the right corner, labelled s "
       "prime, and from the bottom corner an edge labelled r prime goes to the right corner. The edges s and s prime "
       "are thick. At the right corner stand the words s prime r equals r prime s.")

SIZE = (3.4, 1.7)


@figure("a18-oreq-square", size=SIZE, aspect="equal", alt=ALT)
def draw(c):
    L, T, B, R = (0.0, 0.0), (1.6, 0.9), (1.6, -0.9), (3.2, 0.0)
    for p in (L, T, B, R):
        c.point(p, r=2.0)
    edges = [(L, T, "r", "above left", False), (T, R, "s'", "above right", True),
             (L, B, "s", "below left", True), (B, R, "r'", "below right", False)]
    for p, q, lab, pos, thick in edges:
        a, b = short(p, q, 0.13)
        c.arrow(a, b, color="accent" if thick else "ink", width=style.CURVE + 0.4 if thick else style.VECTOR)
        c.label(mid(p, q), lab, pos=pos, gap=4)
    c.label(R, "s' r = r' s", pos="right", gap=5)
    check_labels(c, SIZE)
