"""A18, Chapter 7, fig:skpl-torus. The weights of conjugation by x and y on the monomials of the quantum torus. Every label box is computed and asserted clear of the lines, dots and other labels."""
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


# The quantum torus for a sample q != 0: monomials (c, a, b) = c x^a y^b, product q^(b c') x^(a+a') y^(b+b').
Q = 0.8 * np.exp(0.7j)


def mul(m1, m2):
    (c1, a1, b1), (c2, a2, b2) = m1, m2
    return (c1 * c2 * Q ** (b1 * a2), a1 + a2, b1 + b2)


for a in range(-2, 3):
    for b in range(-2, 3):
        m = (1, a, b)
        cx = mul(mul((1, 1, 0), m), (1, -1, 0))       # x m x^(-1)
        cy = mul(mul((1, 0, 1), m), (1, 0, -1))       # y m y^(-1)
        assert cx[1:] == (a, b) and np.isclose(cx[0], Q ** (-b))
        assert cy[1:] == (a, b) and np.isclose(cy[0], Q ** a)
        inv = (Q ** (a * b), -a, -b)
        assert np.isclose(mul(m, inv)[0], 1) and mul(m, inv)[1:] == (0, 0)

ALT = ("A five by five array of points x to the a y to the b, for a and b from minus 2 to 2, with the point 1 at "
       "the center filled. On the left each row carries its weight for conjugation by x: q squared, q, 1, q to the "
       "minus 1, q to the minus 2 from the bottom row up. Below each column carries its weight for conjugation by y: "
       "q to the minus 2 up to q squared from left to right.")

SIZE = (3.4, 2.8)
D = 0.42
POW = {-2: "q^{-2}", -1: "q^{-1}", 0: "1", 1: "q", 2: "q^2"}


@figure("a18-skpl-torus", size=SIZE, aspect="equal", alt=ALT)
def draw(c):
    c.path([(-2.4 * D, 0), (2.4 * D, 0)], color="light", width=style.GRID)
    c.path([(0, -2.4 * D), (0, 2.4 * D)], color="light", width=style.GRID)
    for a in range(-2, 3):
        for b in range(-2, 3):
            c.point((D * a, D * b), color="accent" if a == b == 0 else "ink", r=2.2 if a == b == 0 else 1.5)
    for b in range(-2, 3):
        c.label((-3.3 * D, D * b), POW[-b], pos="center", size="footnotesize", color="accent")
    for a in range(-2, 3):
        c.label((D * a, -3.0 * D), POW[a], pos="center", size="footnotesize", color="accent")
    c.label((-3.3 * D, 3.1 * D), r"x \, (\cdot) \, x^{-1}", pos="center", size="footnotesize")
    c.label((3.2 * D, -3.0 * D), r"y \, (\cdot) \, y^{-1}", pos="right", gap=2, size="footnotesize")
    c.label((0.08, 0.08), "1", pos="above right", gap=2, size="footnotesize")
    c.label((D * 2, D * 2), "x^2 y^2", pos="above right", gap=3, size="footnotesize")
    check_labels(c, SIZE)
