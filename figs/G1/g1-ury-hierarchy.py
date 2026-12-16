"""G1, Chapter 7, fig:ury-hierarchy. Metrizable, normal, completely regular, regular and Hausdorff as nested classes.

Each class is a rounded box inside the next, and each band between two boxes holds a space of the outer class that
is not in the inner one: the line R (metrizable); [0, omega_1) and the Sorgenfrey line (normal, not metrizable,
Chapter 6); the Sorgenfrey plane and the Moore plane (completely regular, not normal, prop:ury-hierarchy and
exr:ury-moore-cr); Hewitt's regular space on which each continuous real function is constant (hewitt1946); and R with
the K-topology of ex:sax-k-line (Hausdorff, not regular). The program checks that the boxes are nested with room for
the bands and that each example sits in its band and in no inner box.
"""

from mhb.figlib import FULL, figure

NAMES = ["Hausdorff", "regular", "completely regular", "normal", "metrizable"]
RIGHT, TOP, SIDE = 1.45, 0.42, 0.14
BOXES = [(SIDE * i, SIDE * i, 7.4 - RIGHT * i, 3.1 - TOP * i) for i in range(5)]
EXAMPLES = [  # (band, words or math, is math)
    (0, [(r"\text{$\mathbb{R}$, $K$-topology}", True)]),
    (1, [("Hewitt's space", False)]),
    (2, [(r"\mathbb{R}_{\ell}^2", True), ("Moore plane", False)]),
    (3, [(r"[0, \omega_1)", True), (r"\mathbb{R}_{\ell}", True)]),
    (4, [(r"\mathbb{R}", True)]),
]


def inside(p, box):
    return box[0] < p[0] < box[2] and box[1] < p[1] < box[3]


def spot(band, k, n):
    x0, y0, x1, y1 = BOXES[band]
    if band == 4:
        return ((x0 + x1) / 2, (y0 + y1) / 2 - 0.05)
    xm = x1 - RIGHT / 2
    ym = (y0 + y1) / 2 + (0.22 * (n - 1) / 2 - 0.22 * k) * 2
    return (xm, ym)


for a, b in zip(BOXES, BOXES[1:]):
    assert a[0] < b[0] and a[1] < b[1] and b[2] + 1.0 < a[2] and b[3] + 0.3 < a[3]
for band, items in EXAMPLES:
    for k in range(len(items)):
        p = spot(band, k, len(items))
        assert inside(p, BOXES[band]) and all(not inside(p, b) for b in BOXES[band + 1:])
ALT = ("Five nested rounded boxes. From the outside in they are labelled Hausdorff, regular, completely regular, "
       "normal and metrizable. In the strip of each box outside the next one stands an example: R with the "
       "K-topology; Hewitt's space; the Sorgenfrey plane and the Moore plane; the ordinals below omega one and the "
       "Sorgenfrey line. The line R sits in the innermost box.")


@figure("g1-ury-hierarchy", size=(FULL, 2.2), alt=ALT)
def hierarchy(c):
    for i, (x0, y0, x1, y1) in enumerate(BOXES):
        c.rounded_rect(x0, y0, x1, y1, r=0.12, color="accent" if i else "ink", width=0.7)
        c.text((x0 + 0.1, y1 - 0.2), NAMES[i], pos="right", size="footnotesize")
    for band, items in EXAMPLES:
        for k, (s, is_math) in enumerate(items):
            p = spot(band, k, len(items))
            if is_math:
                c.label(p, s, pos="center", size="footnotesize")
            else:
                c.text(p, s, pos="center", size="footnotesize")
