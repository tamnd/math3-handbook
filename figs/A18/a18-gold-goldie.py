"""A18, Chapter 4, fig:gold-goldie. The logic of the proof of thm:gold-goldie: from semiprime and left Goldie through Sing(R) = 0 and regular elements in essential left ideals to the Ore condition and a semisimple ring of fractions, and back by Step 3. Checked: the boxes do not overlap, each arrow joins the boxes that it names, and every label box is clear of the lines and of the other labels."""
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


H = 0.2
BOXES = {
    "A": ((0.9, 1.0), 0.85, r"R\text{ semiprime, left Goldie}"),
    "B": ((2.75, 1.0), 0.6, r"\operatorname{Sing}(R) = 0"),
    "C": ((4.45, 1.0), 0.78, r"\text{regular } c \in E \subseteq_e R"),
    "D": ((4.45, 0.0), 0.78, r"\text{Ore condition}"),
    "E": ((2.55, 0.0), 0.6, r"Q\text{ semisimple}"),
}
names = list(BOXES)
for i, a in enumerate(names):
    for b in names[i + 1:]:
        (pa, wa, _), (pb, wb, _) = BOXES[a], BOXES[b]
        assert abs(pa[0] - pb[0]) > wa + wb + 0.1 or abs(pa[1] - pb[1]) > 2 * H + 0.2, (a, b)

ALT = ("A diagram of five boxes. Top row: R semiprime and left Goldie, then Sing of R equals 0, then a regular element c in "
       "each essential left ideal E. An arrow marked Step 1 goes down to the box Ore condition, and an arrow marked Step 2 "
       "goes left to the box Q semisimple. An arrow marked Step 3 goes from Q semisimple back to the first box.")

SIZE = (5.3, 1.55)


def edge(name, side):
    (x, y), w, _ = BOXES[name]
    return {"l": (x - w, y), "r": (x + w, y), "t": (x, y + H), "b": (x, y - H)}[side]


@figure("a18-gold-goldie", size=SIZE, aspect="equal", alt=ALT)
def draw(c):
    for name, ((x, y), w, text) in BOXES.items():
        c.rounded_rect(x - w, y - H, x + w, y + H, 0.06, color="accent" if name in "AE" else "ink", width=style.VECTOR)
        c.label((x, y), text, pos="center", size="footnotesize")
    g = 0.04
    c.arrow(*short(edge("A", "r"), edge("B", "l"), g), color="muted")
    c.arrow(*short(edge("B", "r"), edge("C", "l"), g), color="muted")
    c.arrow(*short(edge("C", "b"), edge("D", "t"), g), color="muted")
    c.label((4.45, 0.5), r"\text{Step 1}", pos="right", gap=5, size="footnotesize")
    c.arrow(*short(edge("D", "l"), edge("E", "r"), g), color="muted")
    c.label(mid(edge("D", "l"), edge("E", "r")), r"\text{Step 2}", pos="below", gap=4, size="footnotesize")
    p = edge("E", "l")
    c.path([(p[0] - g, 0.0), (0.9, 0.0), (0.9, 0.55)], color="accent", width=style.VECTOR)
    c.arrow((0.9, 0.55), (0.9, 1.0 - H - g), color="accent")
    c.label((1.55, 0.0), r"\text{Step 3}", pos="below", gap=4, size="footnotesize")
    check_labels(c, SIZE)
