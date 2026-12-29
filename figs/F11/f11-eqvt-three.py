"""F11, Chapter 3, fig:eqvt-three. The three definitions of an equivalence and the maps between them.

The three types biinv(f), isHAE(f) and isContrMap(f) sit at the corners of a triangle, and the type of inverses
with two homotopies sits inside it. Five arrows follow the cycle of Section 3.5: biinv to the middle (one inverse
from two), the middle to isHAE (the change of one homotopy), isHAE to isContrMap (the centers), isContrMap to the
middle (an inverse from the centers), and the middle back to biinv. The two arrows between biinv and the middle are
drawn side by side. The program places the nodes, cuts each arrow at the boxes of its ends, and checks that each
arrow starts and ends outside the boxes and that the two parallel arrows do not meet.
"""

import numpy as np

from mhb.figlib import figure

W, H = 5.2, 2.9
NODES = {
    "bi": ((2.6, 2.55), (0.55, 0.17), r"\mathrm{biinv}(f)"),
    "mid": ((2.6, 1.45), (1.05, 0.17), None),
    "hae": ((0.75, 0.3), (0.62, 0.17), r"\mathrm{isHAE}(f)"),
    "cm": ((4.45, 0.3), (0.72, 0.17), r"\mathrm{isContrMap}(f)"),
}


def box_exit(center, half, toward):
    c = np.asarray(center, float)
    d = np.asarray(toward, float) - c
    s = min(half[0] / abs(d[0]) if d[0] else np.inf, half[1] / abs(d[1]) if d[1] else np.inf)
    return c + s * d


def edge(a, b, offset=0.0, gap=0.06):
    """The arrow from node a to node b, moved sideways by offset, cut at both boxes with a gap."""
    (ca, ha, _), (cb, hb, _) = NODES[a], NODES[b]
    ca, cb = np.asarray(ca, float), np.asarray(cb, float)
    d = (cb - ca) / np.linalg.norm(cb - ca)
    n = np.array([-d[1], d[0]])
    p = box_exit(ca, ha, cb) + offset * n + gap * d
    q = box_exit(cb, hb, ca) + offset * n - gap * d
    return p, q


EDGES = [
    ("bi", "mid", 0.12, "one inverse from two", "right"),
    ("mid", "bi", 0.12, "two from one", "left"),
    ("mid", "hae", 0.0, "change of one homotopy", "above left"),
    ("hae", "cm", 0.0, "centers of the fibers", "below"),
    ("cm", "mid", 0.0, "inverse from the centers", "above right"),
]
ARROWS = [edge(a, b, o) for a, b, o, _, _ in EDGES]
for (p, q), (a, b, *_ ) in zip(ARROWS, EDGES):
    for node, pt in ((a, p), (b, q)):
        (cx, cy), (hx, hy), _ = NODES[node]
        assert abs(pt[0] - cx) >= hx - 1e-9 or abs(pt[1] - cy) >= hy - 1e-9
(p0, q0), (p1, q1) = ARROWS[0], ARROWS[1]
assert abs(p0[0] - q1[0]) > 0.15                         # the two arrows between biinv and the middle are apart
ALT = ("A triangle of three boxes: biinv of f at the top, isHAE of f at the bottom left, isContrMap of f at the "
       "bottom right, and a box in the middle labelled inverse with two homotopies. Two arrows join the top box and "
       "the middle box, one each way, labelled one inverse from two and two from one. An arrow labelled change of "
       "one homotopy goes from the middle to isHAE, an arrow labelled centers of the fibers goes from isHAE to "
       "isContrMap, and an arrow labelled inverse from the centers goes from isContrMap to the middle.")


@figure("f11-eqvt-three", size=(W, H), alt=ALT)
def three(c):
    c.view(0, W, 0, H)
    for key, ((x, y), (hx, hy), text) in NODES.items():
        c.rounded_rect(x - hx, y - hy, x + hx, y + hy, 0.06, color="muted", width=0.5)
        if text:
            c.label((x, y), text, pos="center", size="footnotesize")
        else:
            c.text((x, y), "inverse with two homotopies", pos="center", size="footnotesize")
    for (p, q), (_, _, _, words, pos) in zip(ARROWS, EDGES):
        c.arrow(p, q, color="series1", width=0.7)
        c.text((p + q) / 2, words, pos=pos, size="scriptsize", color="muted")
