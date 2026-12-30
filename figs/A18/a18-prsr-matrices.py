"""A18, Chapter 3, fig:prsr-matrices. The ideals of Z/12 and of M_2(Z/12). Computed: the Hasse diagram and the two primes of Z/12. Every label box is computed and asserted clear of the lines, dots and other labels."""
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


# The ideals of Z/12 are the dZ/12 with d | 12. Compute their inclusions (the cover relation of the Hasse diagram)
# and the primes: dZ/12 is prime exactly when d is a prime. Inclusion dZ/12 in eZ/12 holds exactly when e | d.
DIV = [1, 2, 3, 4, 6, 12]
covers = sorted((d, e) for d in DIV for e in DIV
                if d != e and d % e == 0 and not any(f not in (d, e) and d % f == 0 and f % e == 0 for f in DIV))
assert covers == [(2, 1), (3, 1), (4, 2), (6, 2), (6, 3), (12, 4), (12, 6)]
# dZ/12 is prime when the ring Z/d has no zero divisors, that is d = 2 or d = 3; their intersection is 6Z/12.
primes = [d for d in DIV if d != 1 and all((a * b) % d for a in range(1, d) for b in range(1, d))]
assert primes == [2, 3] and np.lcm(2, 3) == 6


def pos(d, x0):
    """Place dZ/12 by the exponents of 2 and 3 in d."""
    i = {1: 0, 2: 1, 3: 0, 4: 2, 6: 1, 12: 2}[d]
    j = {1: 0, 2: 0, 3: 1, 4: 0, 6: 1, 12: 1}[d]
    return (x0 + 0.62 * (j - i), 1.95 - 0.6 * (i + j))


ALT = ("Two Hasse diagrams of the same shape, joined by an arrow labelled I maps to M 2 of I. Left: the ideals of Z "
       "mod 12, from the top (1), (2) and (3), (4) and (6), (0). Right: M 2 of each. The primes (2), (3), M 2 of (2) "
       "and M 2 of (3) are in the accent colour, and the prime radicals (6) and M 2 of (6) are marked by a ring.")

SIZE = (4.8, 2.3)


def name(d, mat):
    inner = "(0)" if d == 12 else f"({d})"
    return "M_2" + inner if mat else inner


@figure("a18-prsr-matrices", size=SIZE, aspect="equal", alt=ALT)
def draw(c):
    for x0, mat in ((0.9, False), (4.7, True)):
        for d, e in covers:
            p, q = short(pos(d, x0), pos(e, x0), 0.2)
            g = (0.33 if mat else 0.23) - 0.2  # the ring around the ideal of 6 stays clear of the lines
            if d == 6:
                p = short(p, q, g)[0]
            if e == 6:
                q = short(p, q, g)[1]
            c.path([p, q], color="muted", width=style.VECTOR)
        for d in DIV:
            col = "accent" if d in primes else "ink"
            c.label(pos(d, x0), name(d, mat), pos="center", size="footnotesize", color=col)
        p6 = pos(6, x0)
        c.circle(p6, 0.3 if mat else 0.2, color="accent", width=style.AXIS)
    c.label((0.9, 2.3), r"\mathbb{Z}/12", pos="above", gap=0, size="footnotesize")
    c.label((4.7, 2.3), r"M_2(\mathbb{Z}/12)", pos="above", gap=0, size="footnotesize")
    c.arrow((1.6, 1.95), (3.9, 1.95), color="accent")
    c.label((2.75, 1.95), r"I \mapsto M_2(I)", pos="above", gap=3, size="scriptsize")
    check_labels(c, SIZE)
