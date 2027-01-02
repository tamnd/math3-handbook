"""A18, Chapter 8, fig:plyi-divisible. Every label box is computed and asserted clear of the lines, dots and other labels."""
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
from itertools import permutations  # noqa: E402

BLOCKS = ["cb", "ba", "ab"]
W = "".join(BLOCKS)
OTHERS = sorted({"".join(BLOCKS[i] for i in p) for p in permutations(range(3))} - {W}, reverse=True)
assert W == "cbbaab" and len(OTHERS) == 5 and all(o < W for o in OTHERS)
FIRST = [next(i for i in range(6) if o[i] != W[i]) for o in OTHERS]
assert FIRST == [2, 0, 0, 0, 0]
NAMES = {"".join(BLOCKS[i] for i in p): p for p in permutations(range(3))}
S, R = 0.34, 0.42   # cell width, row height

ALT = ("Six rows of six letter cells. The top row is the word c b b a a b, cut into the blocks c b, b a and a b. "
       "Below it are the five other orders of the blocks, from the largest to the smallest: c b a b b a, b a c b a "
       "b, b a a b c b, a b c b b a and a b b a c b. In each of them the first letter that differs from the top "
       "row is shaded: the third letter in the first of them, the first letter in the others.")

SIZE = (3.2, 2.5)


def row(c, y, word, mark, cuts, name):
    e = 0.02
    for i, ch in enumerate(word):
        fill = tz.tint("accent", 0.7) if i == mark else tz.tint("muted", 0.88)
        c.polygon([(i * S + e, y + R / 2 - e), ((i + 1) * S - e, y + R / 2 - e), ((i + 1) * S - e, y - R / 2 + e),
                   (i * S + e, y - R / 2 + e)], fill=fill, color=None)
        c.label(((i + 0.5) * S, y), ch, pos="center", gap=0, size="footnotesize")
    for k in cuts:
        c.path([(k * S, y + R / 2 + 0.02), (k * S, y + R / 2 + 0.1)], color="ink", width=style.AXIS)
        c.path([(k * S, y - R / 2 - 0.02), (k * S, y - R / 2 - 0.1)], color="ink", width=style.AXIS)
    c.label((6 * S + 0.12, y), name, pos="right", gap=3, size="footnotesize", color="muted")


@figure("a18-plyi-divisible", size=SIZE, aspect="equal", alt=ALT)
def draw(c):
    row(c, 0, W, None, [2, 4], r"u_1 u_2 u_3")
    for k, (o, f) in enumerate(zip(OTHERS, FIRST), start=1):
        p = NAMES[o]
        row(c, -k * 0.58 - 0.15, o, f, [2, 4], " ".join("u_%d" % (i + 1) for i in p))
    check_labels(c, SIZE)
