"""A18, Chapter 4, fig:gold-regular. The nested left ideals E, K_1, K_2 and K_3 = 0 of the proof of thm:gold-regular-element, with a_1 in E but not in K_1, a_2 in K_1 but not in K_2, a_3 in K_2. Checked: the boxes are nested, each dot lies in the right region, and the instance M_2(Z) with W = Z(2,1) + Z(0,3) of ex:gold-regular-m2z behaves as the text says. Every label box is clear of the lines, of the dots and of the other labels."""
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


def mul(A, B):
    return [[sum(A[i][k] * B[k][j] for k in range(2)) for j in range(2)] for i in range(2)]


a1, a2 = [[2, 1], [0, 0]], [[0, 0], [0, 3]]
assert mul(a1, a1) == [[2 * x for x in r] for r in a1] and mul(a2, a2) == [[3 * x for x in r] for r in a2]
assert mul(a2, a1) == [[0, 0], [0, 0]]                     # a_2 a_1 = 0
c0 = [[a1[i][j] + a2[i][j] for j in range(2)] for i in range(2)]
assert c0[0][0] * c0[1][1] - c0[0][1] * c0[1][0] == 6      # c is regular

BOX = {"E": (0.0, 0.0, 4.7, 2.3), "K1": (1.5, 0.15, 4.55, 2.0), "K2": (2.8, 0.3, 4.4, 1.6)}
DOTS = {"a_1": (0.7, 1.0), "a_2": (2.1, 0.9), "a_3": (3.3, 0.8), "0": (4.0, 0.8)}


def inside(p, b):
    return b[0] < p[0] < b[2] and b[1] < p[1] < b[3]


keys = ["E", "K1", "K2"]
for i in range(2):
    o, n = BOX[keys[i]], BOX[keys[i + 1]]
    assert o[0] < n[0] and o[1] < n[1] and n[2] < o[2] and n[3] < o[3]
for j, name in enumerate(["a_1", "a_2", "a_3"]):
    assert inside(DOTS[name], BOX[keys[j]])
    assert j == 2 or not inside(DOTS[name], BOX[keys[j + 1]])

ALT = ("Three nested rounded boxes. The outer box is E, the middle box is K 1, the set of the elements of E that kill a 1, "
       "and the inner box is K 2. The dot a 1 lies in E outside K 1, the dot a 2 lies in K 1 outside K 2, the dot a 3 and "
       "the dot for K 3 equal to 0 lie in K 2. Below: c equals a 1 plus a 2 plus a 3.")

SIZE = (4.7, 2.6)


@figure("a18-gold-regular", size=SIZE, aspect="equal", alt=ALT)
def draw(c):
    cols = {"E": "ink", "K1": "ink", "K2": "ink"}
    for k, b in BOX.items():
        c.rounded_rect(*b, 0.12, color=cols[k], width=style.VECTOR)
    c.label((0.12, 2.12), "E", pos="right", gap=2, size="footnotesize")
    c.label((1.62, 1.82), r"K_1 = E \cap \ell(a_1)", pos="right", gap=2, size="footnotesize")
    c.label((2.92, 1.42), r"K_2", pos="right", gap=2, size="footnotesize")
    for name, p in DOTS.items():
        c.point(p, color="accent", r=2.2)
        c.label(p, "K_3 = 0" if name == "0" else name, pos="below", gap=5, size="footnotesize")
    c.label((2.35, -0.12), r"c = a_1 + a_2 + a_3", pos="below", gap=2, size="footnotesize")
    check_labels(c, SIZE)
