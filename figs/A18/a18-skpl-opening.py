"""A18, Chapter 7, fig:skpl-opening. The rule x r = sigma(r) x + delta(r), with the operators D and H checked on polynomials. Every label box is computed and asserted clear of the lines, dots and other labels."""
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


# The rules of the operators D (derivative) and H (dilation by q) on k[s], checked on random integer polynomials.
P = np.polynomial.polynomial
rng = np.random.default_rng(7)
Q = 3.0
for _ in range(20):
    r, f = rng.integers(-5, 6, 4).astype(float), rng.integers(-5, 6, 5).astype(float)
    # D(r f) = r D f + r' f
    assert np.allclose(P.polyder(P.polymul(r, f)), P.polyadd(P.polymul(r, P.polyder(f)), P.polymul(P.polyder(r), f)))
    # H(r f) = r(q s) H f, with H g(s) = g(q s): the coefficient of s^i is multiplied by q^i
    H = lambda g: g * Q ** np.arange(len(g))  # noqa: E731
    assert np.allclose(H(P.polymul(r, f)), P.polymul(H(r), H(f)))

ALT = ("Three boxes in a row: x r, then an equals sign, sigma of r times x, a plus sign, and delta of r. Under the "
       "second box the words the twist, under the third the words no x. Below, a small table: for D the twist is r "
       "and the correction r prime; for H the twist is r of q s and the correction 0.")

SIZE = (4.25, 1.75)
YT = 1.3


@figure("a18-skpl-opening", size=SIZE, aspect="equal", alt=ALT)
def draw(c):
    boxes = [(0.55, 0.32, r"x \, r"), (1.75, 0.42, r"\sigma(r) \, x"), (3.05, 0.34, r"\delta(r)")]
    for x, w, t in boxes:
        c.rounded_rect(x - w, YT - 0.19, x + w, YT + 0.19, 0.06, color="accent" if t != r"x \, r" else "ink",
                       width=style.VECTOR)
        c.label((x, YT), t, pos="center")
    c.label((1.1, YT), "=", pos="center")
    c.label((2.43, YT), "+", pos="center")
    c.text((1.75, YT - 0.19), "the twist", pos="below", gap=4, size="footnotesize", color="muted")
    c.text((3.05, YT - 0.19), "no $x$", pos="below", gap=4, size="footnotesize", color="muted")
    c.path([(0.15, 0.62), (3.45, 0.62)], color="light", width=style.GRID)
    for y, row in ((0.42, ("D", "r", "r'")), (0.12, ("H", "r(q s)", "0"))):
        for x, t in zip((0.55, 1.75, 3.05), row):
            c.label((x, y), t, pos="center", size="footnotesize")
    check_labels(c, SIZE)
