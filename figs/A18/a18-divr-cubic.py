"""A18, Chapter 6, fig:divr-cubic. The roots and the cycle are asserted, and every label box is asserted clear of the lines, dots and other labels."""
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


# The roots of f = X^3 + X^2 - 2X - 1 are 2 cos(2 pi j / 7), j = 1, 2, 3, and x -> x^2 - 2 permutes them in a cycle.
ROOTS = [2 * np.cos(2 * np.pi * j / 7) for j in (1, 2, 3)]


def f(x):
    return x ** 3 + x ** 2 - 2 * x - 1


assert all(abs(f(r)) < 1e-12 for r in ROOTS)
assert abs(ROOTS[0] ** 2 - 2 - ROOTS[1]) < 1e-12
assert abs(ROOTS[1] ** 2 - 2 - ROOTS[2]) < 1e-12
assert abs(ROOTS[2] ** 2 - 2 - ROOTS[0]) < 1e-12
assert [round(r, 3) for r in ROOTS] == [1.247, -0.445, -1.802]

ALT = ("The graph of f of X equal to X cubed plus X squared minus 2 X minus 1 between minus 2.2 and 1.6. It crosses "
       "the axis at theta_1 near 1.247, theta_2 near minus 0.445 and theta_3 near minus 1.802. On a second line "
       "under the graph, curved arrows show that x goes to x squared minus 2 sends theta_1 to theta_2, theta_2 to "
       "theta_3 and theta_3 to theta_1.")

SIZE = (4.5, 2.6)
YS = 0.35   # vertical scale of the graph
Y0 = -1.3   # the line under the graph that carries the action of sigma
NAMES = [r"\theta_1", r"\theta_2", r"\theta_3"]


def arc(p, q, h):
    """A parabolic arc from (p, Y0) to (q, Y0) with the height h, without its two end points."""
    t = np.linspace(0, 1, 40)[2:-2]
    return list(zip(p + (q - p) * t, Y0 + h * 4 * t * (1 - t)))


# The arcs above the line stay below the graph: the graph is above -0.6 between theta_3 and theta_1.
XS = np.linspace(-2.2, 1.6, 400)
assert min(YS * f(x) for x in XS if ROOTS[2] <= x <= ROOTS[0]) > Y0 + 0.3 + 0.2


@figure("a18-divr-cubic", size=SIZE, aspect="equal", alt=ALT)
def draw(c):
    c.path([(-2.4, 0), (1.9, 0)], color="muted", width=style.AXIS, arrow="->")
    c.label((1.9, 0), "X", pos="right", gap=3, size="footnotesize")
    c.curve([(x, YS * f(x)) for x in XS])
    c.label((1.6, YS * f(1.6)), "f", pos="right", gap=3, size="footnotesize", color="accent")
    c.path([(-2.4, Y0), (1.9, Y0)], color="light", width=style.GRID)
    for r, n in zip(ROOTS, NAMES):
        c.point((r, 0), color="accent", r=2.0)
        c.helper((r, -0.06), (r, Y0 + 0.06))
        c.point((r, Y0), color="ink", r=2.0)
        c.label((r, Y0), n, pos="below", gap=4, size="footnotesize")
    c.path(arc(ROOTS[0], ROOTS[1], 0.3), color="ink", width=style.VECTOR, arrow="->")
    c.path(arc(ROOTS[1], ROOTS[2], 0.3), color="ink", width=style.VECTOR, arrow="->")
    c.path(arc(ROOTS[2], ROOTS[0], -0.75), color="ink", width=style.VECTOR, arrow="->")
    c.label((1.9, Y0 - 0.45), r"x \mapsto x^2 - 2", pos="right", gap=2, size="footnotesize", color="ink")
    check_labels(c, SIZE)
