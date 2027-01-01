"""A18, Chapter 7, fig:skpl-centre. The central monomials of the quantum plane for q of order 3. Every label box is computed and asserted clear of the lines, dots and other labels."""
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


# q of order 3, as a complex number. By the product rule, x f - f x has the coefficients c_ij (1 - q^j) and
# y f - f y the coefficients c_ij (q^i - 1); a monomial is central exactly when both vanish.
Q = np.exp(2j * np.pi / 3)
NMAX = 6
WITH_X = {(i, j): abs(1 - Q ** j) < 1e-9 for i in range(NMAX + 1) for j in range(NMAX + 1)}
WITH_Y = {(i, j): abs(Q ** i - 1) < 1e-9 for i in range(NMAX + 1) for j in range(NMAX + 1)}
CENTRAL = [p for p in WITH_X if WITH_X[p] and WITH_Y[p]]
assert sorted(CENTRAL) == [(i, j) for i in (0, 3, 6) for j in (0, 3, 6)]
assert all(WITH_X[(i, j)] == (j % 3 == 0) and WITH_Y[(i, j)] == (i % 3 == 0) for i, j in WITH_X)

ALT = ("A seven by seven array of points x to the i y to the j, for i and j from 0 to 6. The nine points with i and "
       "j in 0, 3, 6 are filled; the others are hollow. Dashed lines run along the rows j equal to 0, 3, 6, whose "
       "points commute with x, and along the columns i equal to 0, 3, 6, whose points commute with y.")

SIZE = (3.0, 2.8)
D = 0.34


@figure("a18-skpl-centre", size=SIZE, aspect="equal", alt=ALT)
def draw(c):
    top = D * NMAX
    for k in (0, 3, 6):
        c.path([(-0.06, D * k), (top + 0.06, D * k)], color="muted", width=style.CTRL, dash="dashed")
        c.path([(D * k, -0.06), (D * k, top + 0.06)], color="muted", width=style.CTRL, dash="dashed")
    for (i, j) in WITH_X:
        p = (D * i, D * j)
        if (i, j) in CENTRAL:
            c.point(p, color="accent", r=2.4)
        else:
            c.point(p, color="ink", hollow=True)
    for k in range(NMAX + 1):
        c.label((D * k, -0.12), str(k), pos="below", gap=3, size="footnotesize")
        c.label((-0.12, D * k), str(k), pos="left", gap=3, size="footnotesize")
    c.label((top + 0.2, -0.12), "i", pos="below right", gap=3)
    c.label((-0.12, top + 0.2), "j", pos="above left", gap=3)
    check_labels(c, SIZE)
