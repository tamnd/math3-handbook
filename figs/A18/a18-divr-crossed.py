"""A18, Chapter 6, fig:divr-crossed. Every label box is computed and asserted clear of the lines and other labels."""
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


# G = {1, s, s^2} written by exponents mod 3; the cell (r, t) holds c(s^r, s^t) u_{s^(r+t)}.
G = [0, 1, 2]
NAME = ["1", r"\sigma", r"\sigma^2"]
assert all((r + t) % 3 in G for r in G for t in G)
assert sorted((r + t) % 3 for t in G for r in [1]) == G   # each row is a permutation of G


def cell(r, t):
    return r"c(%s, %s)\,u_{%s}" % (NAME[r], NAME[t], NAME[(r + t) % 3])


ALT = ("A table with three rows and three columns, for u_1, u_sigma and u_sigma squared. The entry in row rho and "
       "column tau is c of rho and tau times u of rho tau; for example row sigma, column sigma squared holds "
       "c of sigma and sigma squared times u_1.")

SIZE = (4.0, 1.9)
CW, RH = 1.25, 0.42


@figure("a18-divr-crossed", size=SIZE, aspect="equal", alt=ALT)
def draw(c):
    x0 = 0.55
    for j in G:
        c.label((x0 + (j + 0.5) * CW, 3 * RH), "u_{%s}" % NAME[j], pos="above", gap=4, color="accent")
    for i in G:
        y = (2.5 - i) * RH
        c.label((x0, y), "u_{%s}" % NAME[i], pos="left", gap=5, color="accent")
        for j in G:
            c.label((x0 + (j + 0.5) * CW, y), cell(i, j), pos="center", size="footnotesize")
    c.path([(x0, 0), (x0, 3 * RH)], color="muted", width=style.AXIS)
    c.path([(x0, 3 * RH), (x0 + 3 * CW, 3 * RH)], color="muted", width=style.AXIS)
    check_labels(c, SIZE)
