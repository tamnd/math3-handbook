"""A18, Chapter 4, fig:gold-primes. The image of Z[C_2] in R/P_1 x R/P_2 = Z x Z under a + bg -> (a + b, a - b), for the window -3..3. Checked: the map is a ring homomorphism on a grid of elements, it is injective there, its image in the window is the set of pairs with the same parity, 1 + g maps to (2, 0) and is a zero divisor, and 1 + 2g maps to (3, -1). Every label box is clear of the lines, of the dots and of the other labels."""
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


def pi(a, b):
    return (a + b, a - b)


def mul(x, y):                       # (a + bg)(c + dg) with g^2 = 1
    return (x[0] * y[0] + x[1] * y[1], x[0] * y[1] + x[1] * y[0])


grid = [(a, b) for a in range(-4, 5) for b in range(-4, 5)]
for x in grid:
    for y in grid:
        px, py, pxy = pi(*x), pi(*y), pi(*mul(x, y))
        assert pxy == (px[0] * py[0], px[1] * py[1])
assert len({pi(*x) for x in grid}) == len(grid)
image = {(u, v) for u in range(-3, 4) for v in range(-3, 4) if (u - v) % 2 == 0}
assert image == {pi(a, b) for (a, b) in grid if max(abs(a + b), abs(a - b)) <= 3}
assert pi(1, 1) == (2, 0) and mul((1, 1), (1, -1)) == (0, 0) and pi(1, 2) == (3, -1)

ALT = ("A square grid of integer points from minus 3 to 3 in both directions, with axes R mod P 1 across and R mod P 2 up. "
       "The points whose coordinates have the same parity are filled; the others are small and grey. The point (2, 0) is "
       "marked 1 plus g, and the point (3, minus 1) is marked 1 plus 2 g.")

SIZE = (3.0, 2.75)
S = 0.36


@figure("a18-gold-primes", size=SIZE, aspect="equal", alt=ALT)
def draw(c):
    c.arrow((-3.6 * S, 0), (3.7 * S, 0), color="muted")
    c.arrow((0, -3.6 * S), (0, 3.7 * S), color="muted")
    c.label((3.7 * S, 0), r"R/P_1", pos="right", gap=3, size="footnotesize")
    c.label((0, 3.7 * S), r"R/P_2", pos="above", gap=3, size="footnotesize")
    for u in range(-3, 4):
        for v in range(-3, 4):
            if (u, v) in image:
                c.point((u * S, v * S), color="accent", r=2.0)
            else:
                c.point((u * S, v * S), color="muted", r=0.9)
    c.label((2 * S, 0), r"1 + g", pos="above right", gap=5, size="footnotesize")
    c.label((3 * S, -S), r"1 + 2g", pos="below", gap=6, size="footnotesize")
    check_labels(c, SIZE)
