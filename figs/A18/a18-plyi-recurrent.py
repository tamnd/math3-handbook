"""A18, Chapter 8, fig:plyi-recurrent. Every label box is computed and asserted clear of the lines, dots and other labels."""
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


def fibonacci(n):
    u, v = "b", "ba"
    while len(v) < n:
        u, v = v, v + u
    return v[:n]


LONG = fibonacci(5000)
U = "bb"
# L: the least length such that every factor of LONG of length L contains U (computed on this prefix)
L = next(m for m in range(1, 50) if all(U in LONG[i:i + m] for i in range(len(LONG) - m + 1)))
SHOW = 26
WORD = LONG[:SHOW]
OCC = [i for i in range(SHOW - 1) if WORD[i:i + 2] == U]
assert WORD.startswith("babbababbabba") and L == 6 and OCC == [2, 7, 10, 15, 20, 23]
WIN = [4, 12]    # two windows of length L; each contains an occurrence of U
assert all(any(w <= i and i + 2 <= w + L for i in OCC) for w in WIN)
S = 0.3

ALT = ("A row of 26 letter cells with the start of the Fibonacci word b a b b a b a b b a b b a b a b b a b a b b a "
       "b b a. The six places where the factor b b occurs are shaded. Above the row, two brackets mark windows of "
       "six letters, starting at the fifth and at the thirteenth letter; each window holds a full occurrence of "
       "b b.")

SIZE = (4.6, 1.0)


@figure("a18-plyi-recurrent", size=SIZE, aspect="equal", alt=ALT)
def draw(c):
    e = 0.02
    marked = {j for i in OCC for j in (i, i + 1)}
    for i, ch in enumerate(WORD):
        fill = tz.tint("accent", 0.65) if i in marked else tz.tint("muted", 0.88)
        c.polygon([(i * S + e, S / 2 - e), ((i + 1) * S - e, S / 2 - e), ((i + 1) * S - e, -S / 2 + e),
                   (i * S + e, -S / 2 + e)], fill=fill, color=None)
        c.label(((i + 0.5) * S, 0), ch, pos="center", gap=0, size="footnotesize")
    for k, w in enumerate(WIN):
        y = S / 2 + 0.12
        c.path([(w * S + e, y), (w * S + e, y + 0.1), ((w + L) * S - e, y + 0.1), ((w + L) * S - e, y)],
               color="ink", width=style.AXIS)
        c.label(((w + L / 2) * S, y + 0.1), "L = %d" % L, pos="above", gap=2, size="footnotesize")
    c.label((SHOW * S + 0.05, 0), r"\cdots", pos="right", gap=3, size="footnotesize")
    check_labels(c, SIZE)
