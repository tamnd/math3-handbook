"""A18, Chapter 3, fig:prsr-triangular. The primes of the ring T of upper triangular integer matrices, as in ex:prsr-triangular. Checked on a box of matrices: ker alpha lies in alpha^{-1}(2Z) and alpha^{-1}(3Z). Every label box is computed and asserted clear of the lines, dots and other labels."""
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


# T is the ring of upper triangular integer matrices [[a, b], [0, c]]; alpha and gamma send it to a and to c. The
# ideal alpha^{-1}(pZ) holds ker alpha; check on a box of matrices that ker alpha is inside alpha^{-1}(2Z) and
# alpha^{-1}(3Z), and that these sets differ.
box = [(a, b, c) for a in range(-3, 4) for b in range(-3, 4) for c in range(-3, 4)]
ker_a = {m for m in box if m[0] == 0}
for p in (2, 3):
    assert ker_a < {m for m in box if m[0] % p == 0}
assert {m for m in box if m[0] % 2 == 0} != {m for m in box if m[0] % 3 == 0}

ALT = ("Two trees side by side. Left: ker alpha at the bottom, with lines up to alpha inverse of 2 Z and alpha "
       "inverse of 3 Z, and dots for the other primes p. Right: the same with gamma in place of alpha.")

SIZE = (4.8, 1.7)


@figure("a18-prsr-triangular", size=SIZE, aspect="equal", alt=ALT)
def draw(c):
    for side, (g, x0) in enumerate(((r"\alpha", 0.0), (r"\gamma", 3.1))):
        base = (x0 + 0.7, 0.0)
        tops = [(x0, 1.1), (x0 + 1.4, 1.1)]
        for p, q in zip((2, 3), tops):
            a, b = short(base, q, 0.18)
            c.path([a, b], color="muted", width=style.VECTOR)
            c.label(q, f"{g}^{{-1}}({p}\\mathbb{{Z}})", pos="center", size="footnotesize")
        c.label(base, f"\\ker {g}", pos="center", size="footnotesize", color="accent")
        c.label((x0 + 2.05, 1.1), r"\cdots", pos="center", size="footnotesize")
    check_labels(c, SIZE)
