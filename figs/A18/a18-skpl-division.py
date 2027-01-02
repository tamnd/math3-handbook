"""A18, Chapter 7, fig:skpl-division. Left division of x^3 by x + i in C[x; sigma], computed step by step. Every label box is computed and asserted clear of the lines, dots and other labels."""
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


# C[x; sigma] with complex conjugation: x z = conj(z) x. A polynomial is a list of coefficients, index = degree.
def mono_times_g(c, j):
    """(c x^j)(x + i) = c x^(j+1) + c sigma^j(i) x^j."""
    out = [0j] * (j + 2)
    out[j + 1] += c
    out[j] += c * (1j if j % 2 == 0 else -1j)
    return out


def sub(f, g):
    n = max(len(f), len(g))
    return [(f[k] if k < len(f) else 0) - (g[k] if k < len(g) else 0) for k in range(n)]


# Left division of x^3 by g = x + i, step by step, as in the proof of the division proposition.
f = [0j, 0j, 0j, 1 + 0j]
rows, quot = [f], []
while max(k for k, v in enumerate(f) if abs(v) > 1e-12) >= 1:
    m = max(k for k, v in enumerate(f) if abs(v) > 1e-12)
    c = f[m]          # the leading coefficient of g is 1, and sigma^(m-1)(1) = 1
    quot.append((c, m - 1))
    f = sub(f, mono_times_g(c, m - 1))[:4]
    rows.append(f)
want = [[0, 0, 0, 1], [0, 0, -1j, 0], [0, 1, 0, 0], [-1j, 0, 0, 0]]
assert len(rows) == 4 and all(np.allclose(r, w) for r, w in zip(rows, want))
assert [(complex(c), j) for c, j in quot] == [(1, 2), (-1j, 1), (1, 0)]   # quotient x^2 - i x + 1

ALT = ("A table with the columns x cubed, x squared, x and 1. Its four rows are the remainders x cubed, minus i x "
       "squared, x and minus i, written as coefficients. Arrows between the rows carry the steps minus x squared "
       "times x plus i, plus i x times x plus i, and minus x plus i.")

SIZE = (4.25, 1.8)
XS = [0.5, 1.1, 1.7, 2.3]
YS = [1.2, 0.85, 0.5, 0.15]
NAME = {0: "0", 1: "1", -1j: "-i"}


@figure("a18-skpl-division", size=SIZE, aspect="equal", alt=ALT)
def draw(c):
    for x, h in zip(XS, ["x^3", "x^2", "x", "1"]):
        c.label((x, 1.55), h, pos="center", size="footnotesize")
    c.path([(0.2, 1.4), (2.6, 1.4)], color="light", width=style.GRID)
    for y, r in zip(YS, rows):
        for x, k in zip(XS, (3, 2, 1, 0)):
            v = complex(np.round(r[k], 9))
            c.label((x, y), NAME[v], pos="center", color="muted" if v == 0 else "ink")
    steps = [r"- x^2 (x + i)", r"+ i x (x + i)", r"- (x + i)"]
    for k, t in enumerate(steps):
        c.arrow((2.8, YS[k] - 0.07), (2.8, YS[k + 1] + 0.07), color="accent")
        c.label((2.8, (YS[k] + YS[k + 1]) / 2), t, pos="right", gap=5, size="footnotesize")
    check_labels(c, SIZE)
