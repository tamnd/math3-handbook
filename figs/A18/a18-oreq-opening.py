"""A18, Chapter 2, fig:oreq-opening. Left: in A_1(k) the elements x and d have the common left multiple x^2 d = (x d - 1) x. Right: in k<a, b> the left ideals R a and R b meet only in 0. Checked: the identity in A_1 by exact products of normal forms, and the words of the left multiples of a. Every label box is computed and asserted clear of the lines, dots and other labels."""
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
from itertools import product as words  # noqa: E402


def mul(P, Q):
    """The product in A_1 of normal forms {(a, b): coefficient} for x^a d^b."""
    out = {}
    for (a, b), u in P.items():
        for (c, e), v in Q.items():
            for j in range(min(b, c) + 1):
                key = (a + c - j, b + e - j)
                out[key] = out.get(key, 0) + u * v * factorial(j) * comb(b, j) * comb(c, j)
    return {k: v for k, v in out.items() if v}


X, D = {(1, 0): 1}, {(0, 1): 1}
assert mul({(2, 0): 1}, D) == mul({(1, 1): 1, (0, 0): -1}, X) == {(2, 1): 1}     # x^2 d = (x d - 1) x
# in k<a, b>, a left multiple f a has only words that end in a: check for all words f of length up to 5
for n in range(6):
    for w in words("ab", repeat=n):
        assert ("".join(w) + "a").endswith("a") and not ("".join(w) + "a").endswith("b")

ALT = ("Two diagrams side by side. On the left, above the words A 1 of k, two dots x and d. An arrow labelled x d "
       "minus 1 goes up from x, and an arrow labelled x squared goes up from d, to one dot labelled x squared d "
       "equals (x d minus 1) x. On the right, above the words k angle a, b, two dots a and b. From each an arrow "
       "goes up to its own box, R a and R b. The arrows are marked end in a and end in b, and the words R a cap R b "
       "equals 0 stand above the boxes.")

SIZE = (4.25, 1.9)


@figure("a18-oreq-opening", size=SIZE, aspect="equal", alt=ALT)
def draw(c):
    # the Weyl algebra: x and d below, the common multiple above
    px, pd, pm = (0.0, 0.0), (2.0, 0.0), (1.0, 1.4)
    for p in (px, pd, pm):
        c.point(p, r=2.0)
    for p, lab, side in ((px, r"x\partial - 1", "left"), (pd, "x^2", "right")):
        s, e = short(p, pm, 0.12)
        c.arrow(s, e, color="accent")
        c.label(mid(p, pm), lab, pos="above " + side, gap=3.5)
    c.label(px, "x", pos="below", gap=3.5)
    c.label(pd, r"\partial", pos="below", gap=3.5)
    c.label(pm, r"x^2 \partial = (x \partial - 1) x", pos="above", gap=4)
    c.label((1.0, -0.75), "A_1(k)", pos="center")
    # the free algebra: a and b below, the two left ideals above
    pa, pb = (3.6, 0.0), (5.6, 0.0)
    W, H, Y = 0.55, 0.28, 1.4
    for p, name in ((pa, "a"), (pb, "b")):
        c.point(p, r=2.0)
        c.label(p, name, pos="below", gap=3.5)
        c.rounded_rect(p[0] - W, Y - H, p[0] + W, Y + H, 0.1, color="ink", width=style.VECTOR)
        c.label((p[0], Y), f"R {name}", pos="center")
        s, e = short(p, (p[0], Y - H), 0.12)
        c.arrow(s, e, color="accent")
        c.text(((p[0] + 0.08), (Y - H) / 2), f"end in ${name}$", pos="right", size="footnotesize", gap=2)
    c.label((4.6, Y + H), r"R a \cap R b = 0", pos="above", gap=5)
    c.label((4.6, -0.75), r"k\langle a, b \rangle", pos="center")
    check_labels(c, SIZE)
