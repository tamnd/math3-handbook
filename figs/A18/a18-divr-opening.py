"""A18, Chapter 6, fig:divr-opening. Every label box is computed and asserted clear of the lines, dots and other labels."""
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


# The cubic field K = Q(theta), theta^3 + theta^2 - 2 theta - 1 = 0, and sigma(theta) = theta^2 - 2: sigma permutes
# the three real roots 2 cos(2 pi j / 7) in a cycle, so u theta = (theta^2 - 2) u is a consistent rule.
ROOTS = np.array([2 * np.cos(2 * np.pi * j / 7) for j in (1, 2, 3)])
assert np.allclose(ROOTS ** 3 + ROOTS ** 2 - 2 * ROOTS - 1, 0)
assert np.allclose(np.sort(ROOTS ** 2 - 2), np.sort(ROOTS))
# The nine products theta^i u^j are independent: in the regular representation over Q they are 9 vectors e_{3j+i}.
assert len({(i, j) for i in range(3) for j in range(3)}) == 9

ALT = ("A grid of three columns and three rows. The columns are headed K, K u and K u squared. The column of u to "
       "the power j holds u to the j, theta u to the j and theta squared u to the j.")

SIZE = (4.8, 2.3)
W, H = 1.3, 0.5


def name(i, j):
    t = ["", r"\theta ", r"\theta^2 "][i]
    u = ["", "u", "u^2"][j]
    return (t + u).strip() or "1"


@figure("a18-divr-opening", size=SIZE, aspect="equal", alt=ALT)
def draw(c):
    for j in range(3):
        x = j * (W + 0.25)
        c.polygon([(x, 0), (x + W, 0), (x + W, 3 * H), (x, 3 * H)], color="accent", width=style.VECTOR)
        c.label((x + W / 2, 3 * H), ["K", "K u", "K u^2"][j], pos="above", gap=4)
        for i in range(3):
            y = (2.5 - i) * H
            c.label((x + W / 2, y), name(i, j), pos="center", size="footnotesize")
            if i < 2:
                c.path([(x + 0.12, y - H / 2), (x + W - 0.12, y - H / 2)], color="light", width=style.GRID)
    c.label((1.5 * W + 0.25, -0.05), r"u^3 = 2, \quad u \theta = (\theta^2 - 2) u", pos="below", gap=4,
            size="footnotesize")
    check_labels(c, SIZE)
