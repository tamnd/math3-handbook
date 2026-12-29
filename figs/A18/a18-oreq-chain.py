"""A18, Chapter 2, fig:oreq-chain. The summands R a b^i of the proof of prop:oreq-noetherian-domain and the left ideals L_0 to L_3. Checked in k<a, b>: the words of R a b^i for i = 0, ..., 3 are disjoint. Every label box is computed and asserted clear of the lines, dots and other labels."""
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


from itertools import product as words  # noqa: E402

# In k<a, b> the words of R a b^i are the words w a b^i: the last a is followed by exactly i letters b. So the sets
# of words for i = 0, 1, 2, 3 are disjoint, the sum of the R a b^i is direct, and each L_n adds a new summand.
N = 4
sets = []
for i in range(N):
    sets.append({"".join(w) + "a" + "b" * i for n in range(5) for w in words("ab", repeat=n)})
for i in range(N):
    for j in range(i + 1, N):
        assert not sets[i] & sets[j]
for i, S in enumerate(sets):
    assert all(len(u) - 1 - u.rindex("a") == i for u in S)

ALT = ("Four boxes in a row, R a, R a b, R a b squared, R a b cubed, followed by dots. Arrows labelled times b go "
       "from each box to the next. Under the row four lines of growing length, labelled L 0 to L 3: L n covers the "
       "first n plus 1 boxes.")

SIZE = (4.25, 1.9)


@figure("a18-oreq-chain", size=SIZE, aspect="equal", alt=ALT)
def draw(c):
    DX, W, H = 1.5, 0.5, 0.26
    names = ["R a", "R a b", "R a b^2", "R a b^3"]
    for i, name in enumerate(names):
        x = i * DX
        c.rounded_rect(x - W, -H, x + W, H, 0.08, color="ink", width=style.VECTOR)
        c.label((x, 0.0), name, pos="center")
        if i < N - 1:
            s, e = (x + W + 0.08, 0.0), (x + DX - W - 0.08, 0.0)
            c.arrow(s, e, color="accent")
            c.label(mid(s, e), r"\cdot b", pos="above", gap=3)
    c.label(((N - 1) * DX + W, 0.0), r"\cdots", pos="right", gap=6)
    for n in range(N):
        y = -H - 0.3 - 0.28 * n
        x1 = n * DX + W
        c.path([(-W, y), (x1, y)], color="muted", width=style.VECTOR)
        for x in (-W, x1):
            c.tick((x, y), (1, 0), length=4.0, color="muted", width=style.VECTOR)
        c.label((x1, y), f"L_{n}", pos="right", gap=4, size="footnotesize")
    check_labels(c, SIZE)
