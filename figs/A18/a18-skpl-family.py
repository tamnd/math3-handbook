"""A18, Chapter 7, fig:skpl-family. The examples of the chapter, sorted by sigma and delta. Every label box is computed and asserted clear of the lines, dots and other labels."""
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


# Two facts that the figure states. The quantum Weyl algebra has delta(x^n) = [n]_q x^(n-1); at q = 1 this is the
# derivative n x^(n-1), so the algebra becomes A_1. And delta is a sigma-derivation on monomials:
# q^m [n]_q + [m]_q = [m + n]_q.
def qint(n, q):
    return sum(q ** k for k in range(n))


assert all(qint(n, 1) == n for n in range(12))
for q in (0, -1, 2, 0.37, -1.9):
    for m in range(7):
        for n in range(7):
            assert np.isclose(q ** m * qint(n, q) + qint(m, q), qint(m + n, q))
# For q = 0 the twist sends x to 0 and delta(x) = [1]_0 = 1, so y x = 1.
assert qint(1, 0) == 1

ALT = ("Three boxes side by side. The left box, headed delta equal to 0, lists the quantum plane, the shift algebra, "
       "the ring K t sigma with s mapped to s squared, and C x sigma with complex conjugation. The middle box, "
       "headed sigma equal to 1, lists the Weyl algebra A 1, the Weyl algebras A n, and k y modulo y to the p "
       "with x d by d y. The right box, headed sigma and delta, lists the quantum Weyl algebra, its rule y x minus "
       "q x y equals 1, and the case q equal to 0 with y x equal to 1. A curved arrow labelled q equal to 1 goes "
       "from the right box to the middle box.")

SIZE = (4.8, 2.1)
BOXES = [
    (0.0, 1.62, r"\delta = 0", [r"k_q[x, y] = k[x][y; \sigma]", r"k[y][x; \sigma], \ y \mapsto y + 1",
                                r"K[t; \sigma], \ s \mapsto s^2", r"\mathbb{C}[x; \sigma], \ z \mapsto \bar z"]),
    (1.82, 3.22, r"\sigma = 1", [r"A_1(k) = k[x][\partial; d/dx]", r"A_n(k)", r"k[y]/(y^p) \, [x; d/dy]"]),
    (3.42, 4.62, r"\sigma \text{ and } \delta", [r"A_1^q(k)", r"y x - q x y = 1", r"q = 0 : \ y x = 1"]),
]
TOP, SEP = 1.5, 1.2


@figure("a18-skpl-family", size=SIZE, aspect="equal", alt=ALT)
def draw(c):
    for x0, x1, head, rows in BOXES:
        c.rounded_rect(x0, 0, x1, TOP, 0.07, color="accent", width=style.VECTOR)
        c.label(((x0 + x1) / 2, (TOP + SEP) / 2), head, pos="center", size="footnotesize")
        c.path([(x0 + 0.08, SEP), (x1 - 0.08, SEP)], color="light", width=style.GRID)
        for k, t in enumerate(rows):
            c.label(((x0 + x1) / 2, SEP - 0.24 - 0.27 * k), t, pos="center", size="footnotesize")
    # the arrow q = 1 from the quantum Weyl algebra to the Weyl algebra, above the boxes
    a = np.radians(np.linspace(20, 160, 40))
    cx, r = (2.52 + 3.92) / 2, 0.75
    pts = [(cx + r * np.cos(t), TOP + 0.04 - r * np.sin(20 * np.pi / 180) + r * np.sin(t)) for t in a]
    c.path(pts, color="ink", width=style.VECTOR, arrow="->")
    c.label((cx, TOP + 0.04 - r * np.sin(20 * np.pi / 180) + r), "q = 1", pos="above", gap=2, size="footnotesize")
    check_labels(c, SIZE)
