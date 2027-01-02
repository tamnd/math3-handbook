"""A18, Chapter 9, fig:cpol-opening. Every label box is computed and asserted clear of the lines, dots and other labels."""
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



def mul(a, b):
    return [[sum(a[i][l] * b[l][j] for l in range(2)) for j in range(2)] for i in range(2)]


def sub(a, b):
    return [[a[i][j] - b[i][j] for j in range(2)] for i in range(2)]


def E(i, j):
    return [[1 if (r, s) == (i, j) else 0 for s in range(2)] for r in range(2)]


def add(a, b):
    return [[a[i][j] + b[i][j] for j in range(2)] for i in range(2)]


def comm(x, y):
    return sub(mul(x, y), mul(y, x))


def scalar(m):
    assert m[0][1] == 0 and m[1][0] == 0 and m[0][0] == m[1][1], m
    return m[0][0]


PAIRS = [([[1, 2], [3, 4]], [[0, 1], [1, 0]]), (E(0, 0), add(E(0, 1), E(1, 0))), (E(0, 0), E(0, 1)),
         (E(0, 1), E(1, 0))]
VALUES = [scalar(mul(comm(x, y), comm(x, y))) for x, y in PAIRS]
assert VALUES == [-8, -1, 0, 1]
assert comm(*PAIRS[1]) == sub(E(0, 1), E(1, 0)) and comm(*PAIRS[2]) == E(0, 1)

U = 0.5       # length of one unit of the line
NAMES = {-8: "-8I", -1: "-I", 0: "0", 1: "I"}
SQ = [(-3.6, r"E_{12} - E_{21}", -1), (1.6, r"E_{12}", 0)]   # (place on the line, name, gamma of its square)
HY = 1.0      # height of the squares over the line

ALT = ("A horizontal line of the scalar matrices gamma I, with small ticks at the integers from minus 8 to 1. Dots on "
       "the line mark the values minus 8 I, minus I, 0 and I of the square of a commutator. Above the line are two "
       "small squares, the commutators E 1 2 minus E 2 1 and E 1 2. An arrow goes from the first to minus I, and "
       "from the second to 0.")

SIZE = (4.9, 1.5)


@figure("a18-cpol-opening", size=SIZE, aspect="equal", alt=ALT)
def draw(c):
    c.segment((-9 * U, 0), (2 * U, 0), color="ink", width=style.VECTOR)
    for g in range(-8, 2):
        c.segment((g * U, 0), (g * U, 0.08), color="ink", width=style.AXIS)
    c.label((2 * U, 0), r"\gamma I", pos="right", gap=4, size="footnotesize")
    for g in VALUES:
        c.point((g * U, 0), color="accent")
        c.label((g * U, 0), NAMES[g], pos="below", gap=4, size="footnotesize")
    s = 0.09
    for x, name, g in SQ:
        y = HY
        c.polygon([(x - s, y - s), (x + s, y - s), (x + s, y + s), (x - s, y + s)], fill=tz.tint("muted", 0.6),
                  color="ink", width=style.CTRL)
        c.label((x, y + s), name, pos="above", gap=3, size="footnotesize")
        p, q = short((x, y - s), (g * U, 0), 0.09)
        c.arrow(p, q, color="muted")
    check_labels(c, SIZE)
