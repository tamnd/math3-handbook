"""N11, Chapter 12, fig:esy-shear. A shear of the unit square, its symmetric part and its antisymmetric part, s = 1/2.

The program checks that the two parts add to the shear and that the third one is a rotation to the first order: the
squared lengths of the sides change by s^2/4 only.
"""

from mhb.figlib import FULL, figure
from mhb.figlib.tikz import tint

S = 0.5
FIELDS = [lambda x, y: (S * y, 0.0), lambda x, y: (S / 2 * y, S / 2 * x), lambda x, y: (S / 2 * y, -S / 2 * x)]
NAMES = [r"(s x_2, 0)", r"\frac s2 (x_2, x_1)", r"\frac s2 (x_2, -x_1)"]


def move(f, x, y):
    a, b = f(x, y)
    return (x + a, y + b)


for P in ((0.3, 0.8), (1.0, 1.0)):
    A, B, C = (f(*P) for f in FIELDS)
    assert abs(A[0] - B[0] - C[0]) < 1e-12 and abs(A[1] - B[1] - C[1]) < 1e-12
E1 = move(FIELDS[2], 1, 0)
assert abs(E1[0] ** 2 + E1[1] ** 2 - 1 - S * S / 4) < 1e-12

ALT = ("Three squares, dashed, and their images with a grid of lines. (a) A parallelogram: the upper side has moved "
       "to the right. (b) A rhombus that is longer along the diagonal from the lower left to the upper right. (c) A "
       "square that is turned clockwise.")


@figure("n11-esy-shear", size=(FULL * 0.95, 1.9), panels=3, aspect="equal", alt=ALT)
def draw(*cs):
    for c, f, name in zip(cs, FIELDS, NAMES):
        c.view(-0.12, 1.55, -0.3, 1.45)
        c.polygon([move(f, *p) for p in ((0, 0), (1, 0), (1, 1), (0, 1))], fill=tint("accent", 0.85), color="accent",
                  width=1.2)
        for k in (0.25, 0.5, 0.75):
            c.segment(move(f, k, 0), move(f, k, 1), color="accent", width=0.5)
            c.segment(move(f, 0, k), move(f, 1, k), color="accent", width=0.5)
        c.polygon([(0, 0), (1, 0), (1, 1), (0, 1)], color="ink", width=0.8, dash="dashed")
        c.point((0, 0), "0", pos="left", r=1.5, size="footnotesize")
        c.label((0.62, 1.36), name, pos="center", size="footnotesize")
