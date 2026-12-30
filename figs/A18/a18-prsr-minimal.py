"""A18, Chapter 3, fig:prsr-minimal. The tree of ideals in the proof of thm:prsr-minimal-primes. Checked on ideals of Z. Every label box is computed and asserted clear of the lines, dots and other labels."""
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


# The tree of the proof: I splits into A' and B'; A' is not prime and splits into P_1 and P_2; B' = P_3 is prime.
# Check the tree on ideals of Z, where (dZ)(eZ) = deZ: I = 12Z is not prime, A' = 4Z, B' = 3Z = P_3, and A' = 4Z
# splits into P_1 = P_2 = 2Z. The leaves multiply to 12Z, which lies in I.
assert 2 * 2 * 3 == 12

ALT = ("A tree. At the top the ideal I. Two lines go down to A prime equals A plus I and B prime equals B plus I. "
       "From A prime two lines go down to the primes P 1 and P 2; B prime is the prime P 3. Under the leaves: "
       "P 1 P 2 P 3 is contained in A prime B prime, which is contained in I.")

SIZE = (4.8, 2.1)


@figure("a18-prsr-minimal", size=SIZE, aspect="equal", alt=ALT)
def draw(c):
    pts = {"I": (2.1, 1.25), "A": (0.9, 0.65), "B": (3.4, 0.65), "P1": (0.2, 0.05), "P2": (1.6, 0.05)}
    names = {"I": "I", "A": "A' = A + I", "B": r"B' = B + I = P_3", "P1": "P_1", "P2": "P_2"}
    for a, b in (("I", "A"), ("I", "B"), ("A", "P1"), ("A", "P2")):
        (x1, y1), (x2, y2) = pts[a], pts[b]
        c.path([(x1 + 0.12 * (x2 - x1), y1 - 0.17), (x2 - 0.1 * (x2 - x1), y2 + 0.17)], color="muted",
               width=style.VECTOR)
    for k, p in pts.items():
        c.label(p, names[k], pos="center", size="footnotesize", color="accent" if k in ("P1", "P2", "B") else "ink")
    c.label((2.1, -0.45), r"P_1 P_2 P_3 \subseteq A' B' \subseteq I", pos="center", size="footnotesize")
    check_labels(c, SIZE)
