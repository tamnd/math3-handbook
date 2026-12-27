"""F8, Chapter 1, fig:mstr-imaginary. The pairs over F_3 without (0, 0), and the four lines as new points above.

The program computes the classes of the relation "y = t x for some t != 0" on the 8 pairs, checks that there are 4
classes with 2 pairs each, and that each class has exactly one pair of the form (1, m) or (0, 1).
"""

from itertools import product

from mhb.figlib import FULL, figure, tint

F = range(3)
PAIRS = [p for p in product(F, repeat=2) if p != (0, 0)]
CLASSES = {frozenset(tuple(t * x % 3 for x in p) for t in (1, 2)) for p in PAIRS}
assert len(PAIRS) == 8 and len(CLASSES) == 4 and all(len(k) == 2 for k in CLASSES)
CODES = [(1, 0), (1, 1), (1, 2), (0, 1)]
CLASS = {code: next(k for k in CLASSES if code in k) for code in CODES}
assert len(set(CLASS.values())) == 4 and all(sum(p in CODES for p in k) == 1 for k in CLASSES)

SHAPES = ["square", "circle", "triangle", "diamond"]
ALT = ("Below: a plane with the coordinates 0, 1, 2 on both axes and 8 marks, one for each pair except (0, 0). There "
       "are two squares, two circles, two triangles and two diamonds, and one mark of each shape is filled. Above: a "
       "row of four filled marks, a square, a circle, a triangle and a diamond, for the classes of (1, 0), (1, 1), "
       "(1, 2) and (0, 1). An arrow labelled pi_E goes from the lower part to the upper part.")


@figure("f8-mstr-imaginary", size=(FULL * 0.95, 2.9), alt=ALT)
def imaginary(c):
    def mark(p, shape, filled):
        x, y = p
        fill = "accent" if filled else "white"
        s = 0.1
        if shape == "circle":
            c.circle(p, 0.105, color="accent", width=0.9, fill=fill)
        else:
            pts = {"square": [(x - s, y - s), (x + s, y - s), (x + s, y + s), (x - s, y + s)],
                   "diamond": [(x, y - 0.15), (x + 0.13, y), (x, y + 0.15), (x - 0.13, y)],
                   "triangle": [(x - 0.13, y - 0.09), (x + 0.13, y - 0.09), (x, y + 0.14)]}[shape]
            c.polygon(pts, fill=fill, color="accent", width=0.9)

    s = 0.95
    c.polygon([(-0.4, -0.4), (2 * s + 0.4, -0.4), (2 * s + 0.4, 2 * s + 0.4), (-0.4, 2 * s + 0.4)],
              fill=tint("accent", 0.95), color="ink", width=0.7)
    for k in F:
        c.segment((k * s, 0), (k * s, 2 * s), color="light", width=0.6)
        c.segment((0, k * s), (2 * s, k * s), color="light", width=0.6)
        c.label((k * s, -0.4), str(k), pos="below", size="scriptsize", gap=3)
        c.label((-0.4, k * s), str(k), pos="left", size="scriptsize", gap=3)
    c.label((2 * s + 0.4, -0.4), "x_1", pos="below right", size="footnotesize", gap=3)
    c.label((-0.4, 2 * s + 0.4), "x_2", pos="above left", size="footnotesize", gap=2)
    for code, shape in zip(CODES, SHAPES):
        for p in CLASS[code]:
            mark((p[0] * s, p[1] * s), shape, p in CODES)
    y, mid = 3.85, s
    c.rounded_rect(mid - 3.5, y - 0.55, mid + 3.5, y + 0.35, 0.14, color="ink", width=0.7, fill=tint("accent", 0.95))
    for k, (code, shape) in enumerate(zip(CODES, SHAPES)):
        x = mid - 2.55 + 1.7 * k
        mark((x, y), shape, True)
        c.label((x, y - 0.13), f"({code[0]}, {code[1]})/E", pos="below", size="scriptsize", gap=2)
    c.arrow((mid, 2 * s + 0.5), (mid, y - 0.63), color="ink", width=0.8)
    c.label((mid, 2.88), r"\pi_E", pos="right", size="footnotesize", gap=4)
    c.label((mid + 3.5, y - 0.1), "P_E", pos="right", size="footnotesize", gap=4)
    c.label((2 * s + 0.4, s), "M^2", pos="right", size="footnotesize", gap=4)
