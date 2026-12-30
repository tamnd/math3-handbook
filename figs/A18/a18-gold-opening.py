"""A18, Chapter 4, fig:gold-opening. Left: the square of inclusions Z in Q and M_2(Z) in M_2(Q). Right: one rational matrix as 6^{-1} times an integer matrix. Checked: the product equals the rational matrix entry by entry, 6 is the least common denominator, and every label box is clear of the lines and of the other labels."""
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



from fractions import Fraction as Fr  # noqa: E402
from math import lcm  # noqa: E402

# Right panel: B = [[1/2, 1/3], [0, 1]] = 6^{-1} [[3, 2], [0, 6]].
B = [[Fr(1, 2), Fr(1, 3)], [Fr(0), Fr(1)]]
n = lcm(*[x.denominator for row in B for x in row])
assert n == 6
A = [[int(n * x) for x in row] for row in B]
assert A == [[3, 2], [0, 6]]
assert all(Fr(A[i][j], n) == B[i][j] for i in range(2) for j in range(2))
# The integer matrix 6 I is regular in M_2(Z): its determinant is 36, not 0.
assert 6 * 6 - 0 * 0 == 36

ALT = ("Two panels. Left: a square of four rings, Z top left, Q top right, M 2 of Z bottom left, M 2 of Q bottom right. "
       "Arrows go from Z to Q, labelled n to the minus 1 times a, and from M 2 of Z to M 2 of Q, labelled n to the "
       "minus 1 times A; vertical arrows send a number a to the scalar matrix a I. Right: the matrix with rows one half, "
       "one third and 0, 1 equals 6 to the minus 1 times the integer matrix with rows 3, 2 and 0, 6.")

SIZE = (5.2, 2.0)


def matrix(c, x, y, entries, s):
    """A 2 x 2 array of entries with its centre at (x, y); cells of width s, with brackets on both sides."""
    for i in range(2):
        for j in range(2):
            c.label((x + (j - 0.5) * s, y + (0.5 - i) * s * 0.8), entries[i][j], pos="center", size="footnotesize")
    h = 0.8 * s
    for side in (-1, 1):
        xb = x + side * s * 1.05
        c.path([(xb - side * 0.06, y - h), (xb, y - h), (xb, y + h), (xb - side * 0.06, y + h)],
               color="ink", width=style.AXIS)


@figure("a18-gold-opening", size=SIZE, aspect="equal", alt=ALT)
def draw(c):
    pts = {"Z": (0.0, 1.0), "Q": (1.9, 1.0), "MZ": (0.0, -0.1), "MQ": (1.9, -0.1)}
    names = {"Z": r"\mathbb{Z}", "Q": r"\mathbb{Q}", "MZ": r"M_2(\mathbb{Z})", "MQ": r"M_2(\mathbb{Q})"}
    gap = {"Z": 0.2, "Q": 0.2, "MZ": 0.5, "MQ": 0.5}
    for a, b, lab, pos in (("Z", "Q", r"n^{-1}a", "above"), ("MZ", "MQ", r"n^{-1}A", "below")):
        p, q = (pts[a][0] + gap[a], pts[a][1]), (pts[b][0] - gap[b], pts[b][1])
        c.arrow(p, q, color="accent")
        c.label(mid(p, q), lab, pos=pos, gap=3, size="footnotesize")
    for a, b in (("Z", "MZ"), ("Q", "MQ")):
        p, q = short(pts[a], pts[b], 0.22)
        c.arrow(p, q, color="muted")
    c.label((0.0, 0.45), r"a \mapsto aI", pos="left", gap=3, size="footnotesize")
    for k, p in pts.items():
        c.label(p, names[k], pos="center", size="footnotesize")
    s = 0.36
    x0 = 3.45
    matrix(c, x0, 0.45, [[r"\tfrac12", r"\tfrac13"], ["0", "1"]], s)
    c.label((x0 + 0.62, 0.45), r"= 6^{-1}", pos="right", gap=2, size="footnotesize")
    matrix(c, x0 + 1.62, 0.45, [[str(v) for v in row] for row in A], s)
    check_labels(c, SIZE)
