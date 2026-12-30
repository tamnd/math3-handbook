"""A18, Chapter 3, fig:prsr-opening. Left: products of matrix units in M_2(Z). Right: four ideals M_2(nZ) of M_2(Z). Checked: E_11 E_22 = 0 and E_11 E_12 E_22 = E_12. Every label box is computed and asserted clear of the lines, dots and other labels."""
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


# Left: 2 x 2 integer matrices. E_ij has 1 in row i, column j. Check the two products that the figure shows.
def E(i, j):
    return np.array([[1 if (r, s) == (i, j) else 0 for s in (1, 2)] for r in (1, 2)])


assert not (E(1, 1) @ E(2, 2)).any()
assert (E(1, 1) @ E(1, 2) @ E(2, 2) == E(1, 2)).all()
# Right: the ideals nZ of Z multiply as n Z m Z = nm Z, and M_2(nZ) M_2(mZ) = M_2(nmZ), since M_2(nZ) M_2(mZ) holds
# n m E_11 = (n E_11)(m E_11), and every product of two matrices in it has entries in nmZ.
assert np.gcd(2, 3) == 1 and 2 * 3 == 6

ALT = ("Two panels. Left: in two rows, small two by two grids stand for matrix units, with the entry 1 shaded. "
       "Row one: E 1 1 times E 2 2 equals 0. Row two: E 1 1 times E 1 2 times E 2 2 equals E 1 2. Right: four "
       "ideals of M 2 of Z in a diamond, M 2 of Z at the top, M 2 of 2 Z and M 2 of 3 Z in the middle, and their "
       "product M 2 of 6 Z at the bottom.")

SIZE = (4.8, 2.3)


def grid(c, x, y, cell, s):
    """A 2 x 2 grid with its lower left corner at (x, y); the cell (i, j) of the 1 is shaded."""
    i, j = cell
    u, v = x + (j - 1) * s, y + (2 - i) * s
    c.polygon([(u, v), (u + s, v), (u + s, v + s), (u, v + s)], fill="accent", color=None)
    for k in range(3):
        c.path([(x, y + k * s), (x + 2 * s, y + k * s)], color="ink", width=style.AXIS)
        c.path([(x + k * s, y), (x + k * s, y + 2 * s)], color="ink", width=style.AXIS)


@figure("a18-prsr-opening", size=SIZE, aspect="equal", alt=ALT)
def draw(c):
    s, step = 0.2, 0.75
    rows = [([(1, 1), (2, 2)], "= 0", None), ([(1, 1), (1, 2), (2, 2)], "=", (1, 2))]
    for r, (cells, eq, out) in enumerate(rows):
        y = 0.9 - 1.15 * r
        for k, cell in enumerate(cells):
            x = k * step
            grid(c, x, y, cell, s)
            c.label((x + s, y), f"E_{{{cell[0]}{cell[1]}}}", pos="below", gap=2.5, size="footnotesize")
        xe = len(cells) * step - 0.1
        c.label((xe, y + s), eq, pos="center", size="footnotesize")
        if out:
            grid(c, xe + 0.25, y, out, s)
            c.label((xe + 0.25 + s, y), "E_{12}", pos="below", gap=2.5, size="footnotesize")
    X = 4.3
    pts = {"top": (X, 1.45), "l": (X - 0.85, 0.55), "r": (X + 0.85, 0.55), "bot": (X, -0.35)}
    names = {"top": r"M_2(\mathbb{Z})", "l": r"M_2(2\mathbb{Z})", "r": r"M_2(3\mathbb{Z})", "bot": r"M_2(6\mathbb{Z})"}
    for a, b in (("top", "l"), ("top", "r"), ("l", "bot"), ("r", "bot")):
        p, q = short(pts[a], pts[b], 0.24)
        c.path([p, q], color="muted", width=style.VECTOR)
    for k, p in pts.items():
        c.label(p, names[k], pos="center", size="footnotesize", color="accent" if k == "bot" else "ink")
    check_labels(c, SIZE)
