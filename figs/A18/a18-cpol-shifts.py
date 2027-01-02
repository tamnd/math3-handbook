"""A18, Chapter 9, fig:cpol-shifts. Every label box is computed and asserted clear of the lines, dots and other labels."""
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



def unit(n, i, j):
    m = np.zeros((n, n), dtype=int)
    m[i - 1, j - 1] = 1
    return m


def cycle_start(tup):
    """The permutation a of a cycle tuple (E_{a1 a2}, ..., E_{an a1}), or None for another tuple."""
    a = [i for i, _ in tup]
    ok = sorted(a) == list(range(1, len(a) + 1)) and all(tup[i][1] == a[(i + 1) % len(a)] for i in range(len(a)))
    return a if ok else None


BASE = [(2, 3), (3, 1), (1, 2)]
ROT = [BASE[j:] + BASE[:j] for j in range(3)]
STARTS = [cycle_start(t)[0] for t in ROT]
assert STARTS == [2, 3, 1]
# the term j is Delta E_{a1 a1}: the product of the units is E_{a1 a1}, and the three add up to I
PRODS = [unit(3, *t[0]) @ unit(3, *t[1]) @ unit(3, *t[2]) for t in ROT]
assert all((PRODS[j] == unit(3, STARTS[j], STARTS[j])).all() for j in range(3))
assert (sum(PRODS) == np.eye(3, dtype=int)).all()

R = 0.62      # radius of a triangle
RN = 0.15     # radius of a node
DX = 2.5      # space between the centers of two triangles
ANG = {1: 90, 2: -30, 3: 210}

ALT = ("Three copies of the triangle of nodes 1, 2 and 3, with arrows from 2 to 3, from 3 to 1 and from 1 to 2. In "
       "the first copy the node 2 is filled, in the second the node 3, in the third the node 1. Under them stand the "
       "tuples E 2 3, E 3 1, E 1 2, then E 3 1, E 1 2, E 2 3, then E 1 2, E 2 3, E 3 1, with the labels j equal to 0, "
       "1, 2 and the values Delta E 2 2, Delta E 3 3 and Delta E 1 1. The bottom line says that the three values add "
       "up to Delta I.")

SIZE = (4.9, 2.0)


@figure("a18-cpol-shifts", size=SIZE, aspect="equal", alt=ALT)
def draw(c):
    for j, tup in enumerate(ROT):
        x0 = j * DX
        pos = {k: (x0 + R * np.cos(np.radians(a)), R * np.sin(np.radians(a))) for k, a in ANG.items()}
        for k, p in pos.items():
            first = k == STARTS[j]
            c.circle(p, RN, color="accent" if first else "ink", width=style.VECTOR,
                     fill=tz.tint("accent", 0.55) if first else None)
            c.label(p, str(k), pos="center", gap=0, size="scriptsize")
        for a, b in BASE:
            p, q = short(pos[a], pos[b], RN + 0.05)
            c.arrow(p, q, color="muted")
        text = ", ".join("E_{%d%d}" % t for t in tup)
        c.label((x0, -0.75), "(" + text + ")", pos="center", gap=0, size="footnotesize")
        c.label((x0, -1.2), r"j = %d{:}\ \Delta E_{%d%d}" % (j, STARTS[j], STARTS[j]), pos="center", gap=0,
                size="footnotesize")
    c.label((DX, -1.7), r"\Delta E_{22} + \Delta E_{33} + \Delta E_{11} = \Delta I", pos="center", gap=0,
            size="footnotesize")
    check_labels(c, SIZE)
