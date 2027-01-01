"""A18, Chapter 8, fig:plyi-nil. Every label box is computed and asserted clear of the lines, dots and other labels."""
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


# Nested regions: L contains lambda = Ax, which contains U, which contains T. The dot x lies in L; it need not lie
# in lambda when A has no 1, so it is drawn outside lambda.
ELL = [  # (centre x, centre y, half width, half height, name, place of the name)
    (0.0, 0.0, 2.3, 1.25, "L", (-1.78, 0.3)),
    (0.35, -0.05, 1.75, 1.0, r"\lambda = Ax", (-0.95, 0.0)),
    (0.65, -0.12, 1.2, 0.68, "U", (-0.1, -0.12)),
    (0.95, -0.2, 0.62, 0.36, "T", (0.95, -0.2)),
]
for (x1, y1, a1, b1, *_), (x2, y2, a2, b2, *_) in zip(ELL, ELL[1:]):
    # the inner ellipse lies inside the outer one: test 72 points of its boundary
    t = np.linspace(0, 2 * np.pi, 72)
    px, py = x2 + a2 * np.cos(t), y2 + b2 * np.sin(t)
    assert np.all(((px - x1) / a1) ** 2 + ((py - y1) / b1) ** 2 < 0.97)
X = (-1.75, -0.45)
assert ((X[0] - ELL[0][0]) / ELL[0][2]) ** 2 + ((X[1] - ELL[0][1]) / ELL[0][3]) ** 2 < 1
assert ((X[0] - ELL[1][0]) / ELL[1][2]) ** 2 + ((X[1] - ELL[1][1]) / ELL[1][3]) ** 2 > 1

ALT = ("Four nested ovals. The outer one is the nil left ideal L. Inside it lies lambda equal to A x, inside that "
       "U, and inside that T. A dot marked x lies in L outside lambda. On the right "
       "four lines: x squared is 0, lambda times T is 0, U to the e lies in T, and lambda U to the e plus 1 is "
       "0.")

SIZE = (4.6, 1.9)


@figure("a18-plyi-nil", size=SIZE, aspect="equal", alt=ALT)
def draw(c):
    tints = [0.92, 0.85, 0.75, 0.6]
    for (x, y, a, b, name, p), k in zip(ELL, tints):
        t = np.linspace(0, 2 * np.pi, 144, endpoint=False)
        c.path(np.stack([x + a * np.cos(t), y + b * np.sin(t)], axis=1), color="ink", width=style.AXIS,
               closed=True, fill=tz.tint("accent", k))
        c.label(p, name, pos="center", gap=0, size="footnotesize")
    c.point(X, color="ink", r=1.6)
    c.label(X, "x", pos="above", gap=3, size="footnotesize")
    c.label((2.55, 0.9), r"x^2 = 0", pos="right", gap=2, size="footnotesize")
    c.label((2.55, 0.3), r"\lambda T = 0", pos="right", gap=2, size="footnotesize")
    c.label((2.55, -0.3), r"U^e \subseteq T", pos="right", gap=2, size="footnotesize")
    c.label((2.55, -0.9), r"(\lambda U)^{e+1} = 0", pos="right", gap=2, size="footnotesize")
    check_labels(c, SIZE)
