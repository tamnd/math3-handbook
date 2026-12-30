"""A18, Chapter 2, fig:oreq-pairs. The witnesses of the proof of transitivity in Step 2 of thm:oreq-localization, with the common multiple of Step 1 and the factor e of reversibility. Checked on an instance with scalar denominators. Every label box is computed and asserted clear of the lines, dots and other labels."""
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


# The tree of the proof of transitivity in Step 2: three pairs at the bottom, the pairs of the witnesses above them,
# the common multiple of Step 1, and the factor e of reversibility at the top. Check on an instance in the 2 x 2
# integer matrices with the scalar matrices as S: there the witnesses are scalars, and the relations hold exactly.
from fractions import Fraction as Fr  # noqa: E402

s1, s2, s3 = 2, 3, 5                 # scalar denominators, r_i = q * s_i for one fraction q = 7/1
q = Fr(7)
r1, r2, r3 = q * s1, q * s2, q * s3
a1, b1 = s2, s1                      # a1 s1 = b1 s2 = 6, a1 r1 = b1 r2
a2, b2 = s3, s2                      # a2 s2 = b2 s3 = 15
assert a1 * s1 == b1 * s2 and a1 * r1 == b1 * r2 and a2 * s2 == b2 * s3 and a2 * r2 == b2 * r3
cc, d = a2 * s2, a1 * s1             # c a1 s1 = d a2 s2
assert cc * a1 * s1 == d * a2 * s2 and (cc * b1 - d * a2) * s2 == 0
e = 1                                # here c b1 = d a2 already, so e = 1 works
a, b = e * cc * a1, e * d * b2
assert a * s1 == b * s3 and a * r1 == b * r3

ALT = ("A tree of dots. At the bottom three dots, the pairs s 1 r 1, s 2 r 2 and s 3 r 3. Arrows labelled a 1 and b 1 "
       "join the first two to a dot above them, and arrows labelled a 2 and b 2 join the last two to a second dot. "
       "Arrows labelled c and d join these two dots to a dot in the middle, and an arrow labelled e, marked "
       "reversibility, goes up from it to the top dot, the pair common to all three.")

SIZE = (4.25, 2.5)


@figure("a18-oreq-pairs", size=SIZE, aspect="equal", alt=ALT)
def draw(c):
    P1, P2, P3 = (0.0, 0.0), (2.4, 0.0), (4.8, 0.0)
    Q1, Q2 = (1.2, 1.0), (3.6, 1.0)
    M, Top = (2.4, 2.0), (2.4, 3.0)
    for p in (P1, P2, P3, Q1, Q2, M, Top):
        c.point(p, r=2.0)
    for p, i in ((P1, 1), (P2, 2), (P3, 3)):
        c.label(p, f"(s_{i}, r_{i})", pos="below", gap=4)
    arrows = [(P1, Q1, "a_1", "above left"), (P2, Q1, "b_1", "above right"), (P2, Q2, "a_2", "above left"),
              (P3, Q2, "b_2", "above right"), (Q1, M, "c", "above left"), (Q2, M, "d", "above right"),
              (M, Top, "e", "right")]
    for p, q, lab, pos in arrows:
        s, t = short(p, q, 0.13)
        c.arrow(s, t, color="accent" if lab == "e" else "ink")
        c.label(mid(p, q), lab, pos=pos, gap=4)
    c.label(Q1, r"a_1 s_1 = b_1 s_2", pos="left", gap=12, size="footnotesize")
    c.label(Q2, r"a_2 s_2 = b_2 s_3", pos="right", gap=12, size="footnotesize")
    c.label(M, r"c a_1 s_1 = d a_2 s_2", pos="left", gap=12, size="footnotesize")
    c.label(Top, r"a s_1 = b s_3", pos="left", gap=12, size="footnotesize")
    c.text((2.4, 2.5), "reversibility", pos="right", size="footnotesize", gap=16, color="accent")
    check_labels(c, SIZE)
