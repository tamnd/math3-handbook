"""A18, Chapter 5, fig:prmt-eigenvector. Every label box is computed and asserted clear of the lines, dots and other labels."""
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


# M_2(F_2) with a = [[0,1],[1,1]] and delta(x) = ax + xa. An element [[p,q],[r,s]] has the code p + 2q + 4r + 8s,
# and the sum of two elements is the XOR of their codes. Check the two kernels and that the 16 sums are distinct.
def mat(code):
    return np.array([[code & 1, (code >> 1) & 1], [(code >> 2) & 1, (code >> 3) & 1]])


A = mat(14)
ROWS = [(0, "0"), (9, "1"), (14, "a"), (7, "a^2")]
COLS = [(0, "0"), (6, "g_1"), (11, "g_2"), (13, "g_3")]


def delta(m):
    return (A @ m + m @ A) % 2


assert (A @ A % 2 == (A + np.eye(2, dtype=int)) % 2).all()
assert all(not delta(mat(f)).any() for f, _ in ROWS)
assert all((delta(mat(g)) == mat(g)).all() for g, _ in COLS)
assert sorted(f ^ g for f, _ in ROWS for g, _ in COLS) == list(range(16))

ALT = ("A four by four table of small two by two grids. The rows are labelled 0, 1, a and a squared, the columns 0, "
       "g 1, g 2 and g 3. Each small grid shows one element of the two by two matrices over the field with two "
       "elements, with the entries equal to 1 shaded. The sixteen grids are all different.")

SIZE = (3.8, 2.8)
Q = 0.24     # side of an entry
STEP = 0.8   # distance between two small grids


@figure("a18-prmt-eigenvector", size=SIZE, aspect="equal", alt=ALT)
def draw(c):
    for i, (f, ftext) in enumerate(ROWS):
        for j, (g, gtext) in enumerate(COLS):
            m = mat(f ^ g)
            x0, y0 = j * STEP, -i * STEP
            for r in range(2):
                for s in range(2):
                    x, y = x0 + s * Q, y0 - r * Q
                    sq = [(x, y), (x + Q, y), (x + Q, y - Q), (x, y - Q)]
                    c.polygon(sq, fill=tz.tint("accent", 0.2) if m[r, s] else None, color="muted",
                              width=style.AXIS)
    for i, (_, ftext) in enumerate(ROWS):
        c.label((-0.15, -i * STEP - Q), ftext, pos="left", gap=3, size="footnotesize", color="accent")
    for j, (_, gtext) in enumerate(COLS):
        c.label((j * STEP + Q, 0.12), gtext, pos="above", gap=3, size="footnotesize", color="accent")
    c.label((-0.15, 0.12), "f + g", pos="above left", gap=3, size="footnotesize")
    check_labels(c, SIZE)
