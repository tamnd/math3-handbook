"""A18, Chapter 4, fig:gold-singular. The chain of the left annihilators l(2), l(4), l(8), l(16) in the ring Z/16, drawn as rows of residues. Checked: each row is the set of x with x * 2^k = 0 mod 16, the rows grow, the chain stops at k = 4 where 2^4 = 0, and every nonzero subgroup of Z/16 contains 8, so each l(a) that is not 0 is essential. Every label box is clear of the dots and of the other labels."""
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


N = 16
rows = [frozenset(x for x in range(N) if (x * 2 ** k) % N == 0) for k in (1, 2, 3, 4)]
assert [len(r) for r in rows] == [2, 4, 8, 16]
assert all(rows[i] < rows[i + 1] for i in range(3))      # the chain goes up strictly
assert rows[3] == frozenset(range(N)) and 2 ** 4 % N == 0  # it stops where a^4 = 0
subgroups = {frozenset((k * g) % N for k in range(N)) for g in range(1, N)}
assert all(8 in H for H in subgroups)                      # Z/16 is uniform

ALT = ("Four rows of sixteen dots, for the residues 0 to 15 of Z modulo 16. In the row for l of 2 the dots 0 and 8 are "
       "filled; in the row for l of 4 the multiples of 4; in the row for l of 8 the even residues; in the row for l of 16 "
       "all sixteen. The filled dots grow from row to row.")

SIZE = (5.0, 1.75)
DX, DY = 0.27, 0.32


@figure("a18-gold-singular", size=SIZE, aspect="equal", alt=ALT)
def draw(c):
    for x in range(N):
        c.label((DX * x, 0.3), str(x), pos="center", size="footnotesize")
    names = [r"\ell(2)", r"\ell(4)", r"\ell(8)", r"\ell(16) = R"]
    for k, r in enumerate(rows):
        y = -DY * k
        for x in range(N):
            if x in r:
                c.point((DX * x, y), color="accent", r=2.2)
            else:
                c.point((DX * x, y), color="muted", r=0.9)
        c.label((-0.15, y), names[k], pos="left", gap=4, size="footnotesize")
    check_labels(c, SIZE)
