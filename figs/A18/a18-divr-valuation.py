"""A18, Chapter 6, fig:divr-valuation. The 2-adic claim is checked again, and every label box is asserted clear of the lines and other labels."""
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


from fractions import Fraction as Fr  # noqa: E402
import random  # noqa: E402

# The counts of v_2(N(a)) for the 500 random a of TestTwoAdic in examples/A18/cyclic (go test -v prints them).
COUNTS = {-12: 41, -9: 72, -6: 100, -3: 131, 0: 135, 3: 21}
assert sum(COUNTS.values()) == 500 and all(v % 3 == 0 for v in COUNTS)


# An independent check here: N(a) is the determinant of multiplication by a on the basis 1, theta, theta^2.
def mulx(a):
    """theta * (a0 + a1 theta + a2 theta^2), with theta^3 = 1 + 2 theta - theta^2."""
    a0, a1, a2 = a
    return [a2, a0 + 2 * a2, a1 - a2]


def norm(a):
    cols = [a, mulx(a), mulx(mulx(a))]
    m = [[cols[j][i] for j in range(3)] for i in range(3)]
    return (m[0][0] * (m[1][1] * m[2][2] - m[1][2] * m[2][1]) - m[0][1] * (m[1][0] * m[2][2] - m[1][2] * m[2][0])
            + m[0][2] * (m[1][0] * m[2][1] - m[1][1] * m[2][0]))


def v2(x):
    x, k = Fr(x), 0
    while x.numerator % 2 == 0:
        x, k = x / 2, k + 1
    while x.denominator % 2 == 0:
        x, k = x * 2, k - 1
    return k


assert norm([0, 1, 0]) == 1 and norm([1, 1, 0]) == -1 and norm([2, 0, 0]) == 8
rng = random.Random(7)
for _ in range(300):
    a = [Fr(rng.randint(-20, 20), rng.randint(1, 16)) for _ in range(3)]
    if any(a):
        assert v2(norm(a)) % 3 == 0, a

ALT = ("A bar chart of the 2-adic values of 500 norms. There are bars only at multiples of 3: 41 at minus 12, 72 at "
       "minus 9, 100 at minus 6, 131 at minus 3, 135 at 0 and 21 at 3. There is no bar at 1 or 2.")

SIZE = (4.5, 2.2)
XS = 0.22    # cm per unit of v_2
YS = 0.011   # cm per count


@figure("a18-divr-valuation", size=SIZE, aspect="equal", alt=ALT)
def draw(c):
    c.path([(-13.5 * XS, 0), (4.6 * XS, 0)], color="muted", width=style.AXIS, arrow="->")
    c.label((4.6 * XS, 0), "v_2", pos="right", gap=3, size="footnotesize")
    for v in range(-12, 4):
        c.tick((v * XS, 0), length=2.0, color="muted")
    for v, n in COUNTS.items():
        w = 0.8 * XS
        c.polygon([(v * XS - w, 0), (v * XS + w, 0), (v * XS + w, n * YS), (v * XS - w, n * YS)],
                  fill="accent", color="accent", width=style.AXIS)
        c.label((v * XS, n * YS), str(n), pos="above", gap=2, size="footnotesize")
        c.label((v * XS, 0), str(v), pos="below", gap=4, size="footnotesize")
    for v in (1, 2):
        c.label((v * XS, 0), str(v), pos="below", gap=4, size="footnotesize", color="muted")
    check_labels(c, SIZE)
