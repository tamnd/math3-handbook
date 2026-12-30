"""A18, Chapter 6, fig:divr-artin. Every entry is computed in Q(theta) and every label box is asserted clear of the lines and other labels."""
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


from fractions import Fraction as Fr  # noqa: E402

# Arithmetic in K = Q[X]/(f), f = X^3 + X^2 - 2X - 1, with coefficient lists [c0, c1, c2].
# X^3 = 1 + 2X - X^2


def mul(a, b):
    p = [Fr(0)] * 5
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            p[i + j] += Fr(x) * y
    for k in (4, 3):
        top, p[k] = p[k], 0
        for i in range(3):
            p[k - 3 + i] += top * [1, 2, -1][i]
    return p[:3]


def sig(a):
    """sigma(a), with sigma(X) = X^2 - 2."""
    s = [-2, 0, 1]
    out, pw = [Fr(0)] * 3, [Fr(1), Fr(0), Fr(0)]
    for x in a:
        out = [o + Fr(x) * q for o, q in zip(out, pw)]
        pw = mul(pw, s)
    return out


TH = [0, 1, 0]
TH2 = mul(TH, TH)
BASIS = [[1, 0, 0], TH, TH2]
ROWS = [BASIS, [sig(b) for b in BASIS], [sig(sig(b)) for b in BASIS]]
assert ROWS[1][1] == [-2, 0, 1] and ROWS[1][2] == [3, -1, -1]
assert ROWS[2][1] == [1, -1, -1] and ROWS[2][2] == [2, 1, 0]
assert sig(sig(sig(TH))) == TH
# The determinant is not 0: evaluate at the real root theta_1 = 2 cos(2 pi / 7).
t1 = 2 * np.cos(2 * np.pi / 7)
M = np.array([[float(e[0] + e[1] * t1 + e[2] * t1 ** 2) for e in row] for row in ROWS])
assert abs(np.linalg.det(M)) > 1


TEXT = {(1, 0, 0): "1", (0, 1, 0): r"\theta", (0, 0, 1): r"\theta^2", (-2, 0, 1): r"\theta^2 - 2",
        (3, -1, -1): r"3 - \theta - \theta^2", (1, -1, -1): r"1 - \theta - \theta^2", (2, 1, 0): r"2 + \theta"}


def show(e):
    return TEXT[tuple(int(x) for x in e)]


ALT = ("A three by three matrix. The columns belong to 1, theta and theta squared, the rows to 1, sigma and sigma "
       "squared. The first row is 1, theta, theta squared; the second 1, theta squared minus 2, 3 minus theta minus "
       "theta squared; the third 1, 1 minus theta minus theta squared, 2 plus theta.")

SIZE = (4.3, 1.9)
CW, RH = 1.25, 0.42


@figure("a18-divr-artin", size=SIZE, aspect="equal", alt=ALT)
def draw(c):
    x0 = 0.75
    for j, h in enumerate(["1", r"\theta", r"\theta^2"]):
        c.label((x0 + (j + 0.5) * CW, 3 * RH), h, pos="above", gap=4, color="accent")
    for i, h in enumerate(["1", r"\sigma", r"\sigma^2"]):
        y = (2.5 - i) * RH
        c.label((x0 - 0.12, y), h, pos="left", gap=4, color="accent")
        for j in range(3):
            c.label((x0 + (j + 0.5) * CW, y), show(ROWS[i][j]), pos="center", size="footnotesize")
    # matrix brackets
    for xb, d in ((x0 + 0.05, 1), (x0 + 3 * CW - 0.05, -1)):
        c.path([(xb + 0.1 * d, 3 * RH), (xb, 3 * RH), (xb, 0), (xb + 0.1 * d, 0)], color="ink", width=style.AXIS)
    check_labels(c, SIZE)
