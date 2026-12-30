"""A18, Chapter 4, fig:gold-essential. Left: the subgroup W of Z^2 of the points with x = y mod 3, and the first nonzero point where it meets three lines through 0. Right: two lines through 0 that meet only in 0. Checked: each marked point lies in W and on its line, no smaller nonzero multiple of the direction lies in W, and the two lines on the right meet only in 0. Every label box is clear of the lines, the dots and the other labels."""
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




def in_W(p):
    return (p[0] - p[1]) % 3 == 0


R = 3
LINES = [(1, 0), (0, 1), (1, -1)]
MEET = {}
for d in LINES:
    k = next(k for k in range(1, 10) if in_W((k * d[0], k * d[1])))
    MEET[d] = (k * d[0], k * d[1])
assert MEET == {(1, 0): (3, 0), (0, 1): (0, 3), (1, -1): (3, -3)}
# The index of W in Z^2 is 3: W contains 3 Z^2 and the cosets of (0, 0), (1, 0), (2, 0) are distinct.
assert sum(in_W((x, 0)) for x in range(3)) == 1
# Right: a (1, 1) = b (1, -1) gives a = b and a = -b, so a = b = 0.
assert [(a, b) for a in range(-5, 6) for b in range(-5, 6) if (a, a) == (b, -b)] == [(0, 0)]

ALT = ("Two panels of integer points. Left: the points of the square from minus 3 to 3 in both coordinates; the points "
       "with x minus y divisible by 3 are large and coloured, the others small and grey. Three segments through the "
       "origin, along the x axis, the y axis and the line y equals minus x, end at the coloured points 3 0, 0 3 and "
       "3 minus 3, where each line first meets W. Right: the lines through 1 1 and through 1 minus 1 cross only at "
       "the origin; the points of the first line are coloured, those of the second are dark.")

SIZE = (5.0, 2.4)


@figure("a18-gold-essential", size=SIZE, aspect="equal", alt=ALT)
def draw(c):
    s = 0.33
    for d in LINES:
        q = MEET[d]
        c.path([(-q[0] * s, -q[1] * s), (q[0] * s, q[1] * s)], color="muted", width=style.VECTOR)
    for x in range(-R, R + 1):
        for y in range(-R, R + 1):
            if in_W((x, y)):
                c.point((x * s, y * s), color="accent", r=1.6)
            else:
                c.point((x * s, y * s), color="muted", r=0.8)
    c.label((3 * s, 0), "(3,0)", pos="right", gap=5, size="scriptsize")
    c.label((0, 3 * s), "(0,3)", pos="above", gap=4, size="scriptsize")
    c.label((3 * s, -3 * s), "(3,-3)", pos="right", gap=5, size="scriptsize")
    c.label((0, -3 * s - 0.25), r"W = \{(x,y) : x \equiv y \bmod 3\}", pos="below", gap=2, size="footnotesize")
    X, r2 = 3.9, 2
    for x in range(-r2, r2 + 1):
        for y in range(-r2, r2 + 1):
            if x == y:
                c.point((X + x * s, y * s), color="accent", r=1.6)
            elif x == -y:
                c.point((X + x * s, y * s), color="ink", r=1.3)
            else:
                c.point((X + x * s, y * s), color="muted", r=0.8)
    c.path([(X - r2 * s, -r2 * s), (X + r2 * s, r2 * s)], color="accent", width=style.VECTOR)
    c.path([(X - r2 * s, r2 * s), (X + r2 * s, -r2 * s)], color="muted", width=style.VECTOR)
    c.label((X + r2 * s, r2 * s), r"\mathbb{Z}(1,1)", pos="right", gap=5, size="footnotesize")
    c.label((X + r2 * s, -r2 * s), r"\mathbb{Z}(1,-1)", pos="right", gap=5, size="footnotesize")
    check_labels(c, SIZE)
