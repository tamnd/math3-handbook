"""A18, Chapter 5, fig:prmt-implications. Every label box is computed and asserted clear of the lines, dots and other labels."""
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


# Five classes of rings by their defining conditions, with the arrows of prop:prmt-basic, prop:prmt-radical and
# Chapter 3. Next to each arrow is a ring for which the converse fails. Check the small cases: Z/6 = F_2 x F_3 is
# not prime, since (2)(3) = 0 with 2, 3 nonzero, and it is semiprimitive and semiprime, since 6 is squarefree.
assert (2 * 3) % 6 == 0 and 2 % 6 and 3 % 6
assert all(n * n % 6 for n in range(1, 6))   # no nonzero nilpotent element in Z/6

ALT = ("Five conditions on a ring R. Top row: the ideals of R are 0 and R; then a simple module V with zero "
       "annihilator; then a R b equal to 0 forces a or b to be 0. Bottom row, under the middle and the right: J of R "
       "equal to 0, and the prime radical of R equal to 0. Arrows go from left to right and from top to bottom. The "
       "arrows carry the rings End_k(V), Z, Z mod 6, Z mod 6 and Z localized at p, for which the converse fails.")

SIZE = (5.3, 2.0)

NODES = {"S": (0.0, 1.5), "P": (3.6, 1.5), "Q": (7.6, 1.5), "J": (3.6, 0.0), "N": (7.6, 0.0)}
TEXT = {"S": r"\mathcal{I}(R) = \{0, R\}", "P": r"\operatorname{Ann}(V) = 0", "Q": r"aRb = 0 \Rightarrow 0 \in \{a, b\}",
        "J": r"J(R) = 0", "N": r"\operatorname{Nil}_*(R) = 0"}
HALF = {"S": 1.05, "P": 0.95, "Q": 1.45, "J": 0.6, "N": 0.95}   # half widths in units, for the arrow ends
EDGES = [("S", "P", r"\operatorname{End}_k(V)", "above"), ("P", "Q", r"\mathbb{Z}", "above"),
         ("P", "J", r"\mathbb{Z}/6", "left"), ("Q", "N", r"\mathbb{Z}/6", "right"),
         ("J", "N", r"\mathbb{Z}_{(p)}", "below")]


@figure("a18-prmt-implications", size=SIZE, aspect="equal", alt=ALT)
def draw(c):
    for k, p in NODES.items():
        c.label(p, TEXT[k], pos="center", size="footnotesize")
    for a, b, ring, pos in EDGES:
        (x1, y1), (x2, y2) = NODES[a], NODES[b]
        if y1 == y2:
            s, e = (x1 + HALF[a] + 0.15, y1), (x2 - HALF[b] - 0.15, y2)
        else:
            s, e = (x1, y1 - 0.3), (x2, y2 + 0.3)
        c.path([s, e], color="muted", width=style.VECTOR, arrow="->")
        m = ((s[0] + e[0]) / 2, (s[1] + e[1]) / 2)
        c.label(m, ring, pos=pos, gap=3, size="footnotesize", color="accent")
    check_labels(c, SIZE)
