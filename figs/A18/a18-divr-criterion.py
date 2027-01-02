"""A18, Chapter 6, fig:divr-criterion. Every label box is computed and asserted clear of the lines, dots and other labels."""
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


# The k with b^k a norm form a subgroup e Z of Z, and b^n = N(b) for b in F, so e divides n = 4.
# Top row: e = 2. Bottom row: e = 4, the case of part 2 of the norm criterion.
N = 4
K = range(9)
ROWS = [("e = 2", 2), ("e = 4", 4)]
for _, e in ROWS:
    assert N % e == 0
FILLED = {e: [k for k in K if k % e == 0] for _, e in ROWS}
assert FILLED[2] == [0, 2, 4, 6, 8] and FILLED[4] == [0, 4, 8]

ALT = ("Two rows of nine dots for the powers b to the 0 up to b to the 8. In the top row the dots at 0, 2, 4, 6 and 8 "
       "are filled: b squared is a norm. In the bottom row only the dots at 0, 4 and 8 are filled: b to the 4 is the "
       "first power of b that is a norm.")

SIZE = (4.8, 1.5)
DX = 0.42


@figure("a18-divr-criterion", size=SIZE, aspect="equal", alt=ALT)
def draw(c):
    x0 = 0.9
    for r, (title, e) in enumerate(ROWS):
        y = 0.75 - 0.75 * r
        c.label((x0 - 0.25, y), title, pos="left", gap=2, size="footnotesize")
        c.path([(x0, y), (x0 + 8 * DX, y)], color="light", width=style.GRID)
        for k in K:
            filled = k in FILLED[e]
            c.point((x0 + k * DX, y), color="accent" if filled else "muted", hollow=not filled, r=2.6)
            if r == 0:
                c.label((x0 + k * DX, y), "b^{%d}" % k, pos="above", gap=5, size="footnotesize")
    c.text((x0 + 8 * DX + 0.2, 0.75), "period 2", pos="right", size="footnotesize")
    c.text((x0 + 8 * DX + 0.2, 0.0), "division algebra", pos="right", size="footnotesize")
    check_labels(c, SIZE)
