"""A18, Chapter 6, fig:divr-laurent. Every label box is computed and asserted clear of the lines, dots and other labels."""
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


# f = sum_{i >= -1} a_i t^i and g = sum_{j >= 0} b_j t^j. The term a_i sigma^i(b_j) sits at (i, j) and belongs to
# the coefficient of t^k with k = i + j; the line i + j = k holds the k + 2 terms with -1 <= i <= k.
I = range(-1, 4)
J = range(0, 5)
for k in range(-1, 4):
    terms = [(i, j) for i in range(-1, k + 1) for j in range(0, k + 2) if i + j == k]
    assert len(terms) == k + 2

ALT = ("A grid of dots at the points (i, j) with i from minus 1 to 3 and j from 0 to 4. Each dot stands for the term "
       "a_i sigma to the i of b_j. Lines of slope minus 1 join the dots with i plus j equal to k, for k from minus 1 "
       "to 3; each line holds finitely many dots.")

SIZE = (4.3, 2.6)
S = 0.45


@figure("a18-divr-laurent", size=SIZE, aspect="equal", alt=ALT)
def draw(c):
    YA, XA = -1.3 * S, -1.8 * S   # the axes
    c.path([(XA - 0.1 * S, YA), (4.9 * S, YA)], color="muted", width=style.AXIS, arrow="->")
    c.path([(XA, YA - 0.1 * S), (XA, 5.0 * S)], color="muted", width=style.AXIS, arrow="->")
    c.label((4.9 * S, YA), "i", pos="right", gap=3, size="footnotesize")
    c.label((XA, 5.0 * S), "j", pos="above", gap=3, size="footnotesize")
    for i in I:
        c.tick((i * S, YA), length=2.0, color="muted")
        c.label((i * S, YA), str(i), pos="below", gap=3, size="footnotesize")
    for j in J:
        c.tick((XA, j * S), direction=(1, 0), length=2.0, color="muted")
        c.label((XA, j * S), str(j), pos="left", gap=3, size="footnotesize")
    for k in range(-1, 4):
        lo, hi = -1, k          # i from -1 to k, so j = k - i from k + 1 down to 0
        c.path([((lo - 0.25) * S, (k - lo + 0.25) * S), ((hi + 0.25) * S, (k - hi - 0.25) * S)],
               color="ink", width=style.AXIS)
        c.label(((hi + 0.25) * S, (k - hi - 0.25) * S), "k = %d" % k, pos="below right", gap=4,
                size="scriptsize")
    for i in I:
        for j in J:
            c.point((i * S, j * S), color="accent" if i + j <= 3 else "muted", r=1.8)
    check_labels(c, SIZE)
