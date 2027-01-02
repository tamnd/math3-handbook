"""A18, Chapter 9, fig:cpol-cycle. Every label box is computed and asserted clear of the lines, dots and other labels."""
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



def unit(n, i, j):
    m = np.zeros((n, n), dtype=int)
    m[i - 1, j - 1] = 1
    return m


A = (2, 3, 1)
TUPLE = [(A[i], A[(i + 1) % 3]) for i in range(3)]
assert TUPLE == [(2, 3), (3, 1), (1, 2)]
PROD = unit(3, *TUPLE[0]) @ unit(3, *TUPLE[1]) @ unit(3, *TUPLE[2])
assert (PROD == unit(3, 2, 2)).all()

R = 1.0       # radius of the triangle of the nodes
RN = 0.2      # radius of a node
ANG = {1: 90, 2: -30, 3: 210}
POS = {k: (R * np.cos(np.radians(a)), R * np.sin(np.radians(a))) for k, a in ANG.items()}

ALT = ("Three circles marked 1, 2 and 3 at the corners of a triangle, 1 at the top, 2 at the lower right and 3 at the "
       "lower left. A short arrow marked start points to 2. Arrows go from 2 to 3, marked E 2 3, from 3 to 1, marked "
       "E 3 1, and from 1 to 2, marked E 1 2. At the right stands the product E 2 3 E 3 1 E 1 2 equal to E 2 2.")

SIZE = (4.3, 1.8)


@figure("a18-cpol-cycle", size=SIZE, aspect="equal", alt=ALT)
def draw(c):
    for k, p in POS.items():
        c.circle(p, RN, color="accent" if k == A[0] else "ink", width=style.VECTOR)
        c.label(p, str(k), pos="center", gap=0, size="footnotesize")
    for i, j in TUPLE:
        p, q = np.asarray(POS[i]), np.asarray(POS[j])
        a, b = short(p, q, RN + 0.06)
        c.arrow(a, b, color="ink")
        m = (p + q) / 2
        c.label(m, "E_{%d%d}" % (i, j), pos=float(np.degrees(np.arctan2(m[1], m[0]))), gap=4, size="footnotesize")
    s = np.asarray(POS[A[0]])
    c.arrow(s + (0.55, -0.25), s + (RN + 0.05, -0.05), color="accent")
    c.label(s + (0.55, -0.25), r"\text{start}", pos="below", gap=2, size="footnotesize")
    c.label((2.0, 0.0), r"E_{23} E_{31} E_{12} = E_{22}", pos="right", gap=0, size="footnotesize")
    check_labels(c, SIZE)
