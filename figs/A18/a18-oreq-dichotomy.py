"""A18, Chapter 2, fig:oreq-dichotomy. The two cases of thm:oreq-jategaonkar. Checked on k<a, b>: the left multiples of a and of b meet only in 0. Every label box is computed and asserted clear of the lines, dots and other labels."""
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


# The two cases of thm:oreq-jategaonkar for a domain R over a field k and nonzero a, b. The left branch is the
# condition of Ore for the pair; the right branch is part 1 of the theorem. Check of the right branch on k<a, b>:
# a left multiple of a has words ending in a, one of b words ending in b (all words up to length 5), so they meet
# only in 0, and the theorem says that a and b generate a free algebra, which they do by definition.
from itertools import product as words  # noqa: E402

ends_a = {"".join(w) + "a" for n in range(6) for w in words("ab", repeat=n)}
ends_b = {"".join(w) + "b" for n in range(6) for w in words("ab", repeat=n)}
assert not ends_a & ends_b

ALT = ("A tree. At the top: a domain R over k. Two arrows go down. The left arrow leads to R a cap R b not 0 for "
       "all a, b not 0, and then down to: a division ring of left fractions. The right arrow leads to R a cap R b "
       "equals 0 for some a, b not 0, and then down, by an arrow marked Jategaonkar, to: a, b generate a free algebra.")

SIZE = (4.25, 1.9)


@figure("a18-oreq-dichotomy", size=SIZE, aspect="equal", alt=ALT)
def draw(c):
    top, l1, r1 = (2.5, 2.0), (0.9, 1.0), (4.1, 1.0)
    l2, r2 = (0.9, 0.0), (4.1, 0.0)
    c.text(top, "a domain $R$ over $k$", pos="center")
    c.label(l1, r"R a \cap R b \neq 0 \text{ for all } a, b \neq 0", pos="center", size="footnotesize")
    c.label(r1, r"R a \cap R b = 0 \text{ for some } a, b \neq 0", pos="center", size="footnotesize")
    c.text(l2, "a division ring of left fractions", pos="center", size="footnotesize")
    c.text(r2, "$a, b$ generate a free algebra", pos="center", size="footnotesize")
    for p, q in ((top, l1), (top, r1), (l1, l2), (r1, r2)):
        s = (p[0] + 0.2 * (q[0] - p[0]), p[1] - 0.2)
        e = (q[0] - 0.05 * (q[0] - p[0]), q[1] + 0.2)
        c.arrow(s, e, color="accent" if q in (r1, r2) else "ink")
    c.text(mid((r1[0], 0.8), (r2[0], 0.2)), "Jategaonkar", pos="right", size="footnotesize", gap=5, color="accent")
    check_labels(c, SIZE)
