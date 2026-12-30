"""A18, Chapter 2, fig:oreq-one-sided. The eight words of length 3 in t and s t in k(s)[t; sigma], each at its exponent N of s^N t^3. Checked by the product of monomials (s^a t^i)(s^b t^j) = s^(a + b 2^i) t^(i + j). Every label box is computed and asserted clear of the lines, dots and other labels."""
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


from itertools import product  # noqa: E402

# K[t; sigma] with sigma(s) = s^2 on monomials: (s^a t^i)(s^b t^j) = s^(a + b 2^i) t^(i + j). The word with the
# letters s^e1 t, s^e2 t, s^e3 t equals s^N t^3 with N = e1 + 2 e2 + 4 e3, so the eight words give N = 0, ..., 7.


def mono_mul(u, v):
    (a, i), (b, j) = u, v
    return (a + b * 2 ** i, i + j)


place = {}
for eps in product((0, 1), repeat=3):
    m = (0, 0)
    for e in eps:
        m = mono_mul(m, (e, 1))
    assert m == (eps[0] + 2 * eps[1] + 4 * eps[2], 3)
    place[m[0]] = eps
assert sorted(place) == list(range(8))

ALT = ("A number line with the marks N equals 0 to 7. At each mark stands one word of length 3 in t and s t, "
       "alternately above and below the line: t t t at 0, s t t t at 1, t s t t at 2, and so on up to s t s t s t "
       "at 7. Each word equals s to the N t cubed.")

SIZE = (4.5, 1.5)


@figure("a18-oreq-one-sided", size=SIZE, aspect="equal", alt=ALT)
def draw(c):
    DX = 0.8
    c.path([(-0.3, 0.0), (7 * DX + 0.4, 0.0)], color="ink", width=style.AXIS, arrow="->")
    c.label((7 * DX + 0.4, 0.0), "N", pos="right", gap=2)
    for n in range(8):
        x = n * DX
        c.point((x, 0.0), r=1.8)
        word = r" \, ".join("st" if e else "t" for e in place[n])
        up = n % 2 == 0
        c.label((x, 0.0), str(n), pos="below" if up else "above", gap=4, size="footnotesize")
        c.label((x, 0.0), word, pos="above" if up else "below", gap=16, size="footnotesize")
        c.segment((x, 0.07 if up else -0.07), (x, 0.22 if up else -0.22), color="muted", width=style.AXIS)
    check_labels(c, SIZE)
