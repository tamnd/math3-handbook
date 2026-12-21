"""T4, Chapter 11, fig:cnum-opening.

Three right triangles with rational sides, of areas 5, 6 and 7, drawn to one scale with the longer leg across.
Under each triangle of area n stand the three squares (c/2)^2 - n, (c/2)^2 and (c/2)^2 + n, which form an
arithmetic progression with difference n.

The method: the program checks with exact fractions that each triple is a right triangle of area n, and that the
three numbers (c/2)^2 - n, (c/2)^2 and (c/2)^2 + n are the squares printed under it.
"""

from fractions import Fraction as Fr

from mhb.figlib import FULL, figure

TRI = [
    (5, Fr(3, 2), Fr(20, 3), Fr(41, 6), (Fr(31, 12), Fr(41, 12), Fr(49, 12))),
    (6, Fr(3), Fr(4), Fr(5), (Fr(1, 2), Fr(5, 2), Fr(7, 2))),
    (7, Fr(35, 12), Fr(24, 5), Fr(337, 60), (Fr(113, 120), Fr(337, 120), Fr(463, 120))),
]
for n, a, b, c, sq in TRI:
    assert a * a + b * b == c * c and a * b / 2 == n
    h = c / 2
    assert (h * h - n, h * h, h * h + n) == tuple(s * s for s in sq)


def frac(q):
    return str(q.numerator) if q.denominator == 1 else rf"\tfrac{{{q.numerator}}}{{{q.denominator}}}"


ALT = ("Three right triangles side by side, drawn to one scale. The first has legs 3/2 and 20/3 and hypotenuse "
       "41/6, of area 5. The second has legs 3 and 4 and hypotenuse 5, of area 6. The third has legs 35/12 and 24/5 "
       "and hypotenuse 337/60, of area 7. Under each triangle are three squares in arithmetic progression: "
       "the squares of 31/12, 41/12 and 49/12; of 1/2, 5/2 and 7/2; and of 113/120, 337/120 and 463/120.")

GAP = 1.3


@figure("t4-cnum-opening", size=(FULL, 1.95), aspect="equal", alt=ALT)
def opening(cv):
    x0 = 0.0
    for n, a, b, c, sq in TRI:
        w, h = float(b), float(a)       # the longer leg across, the shorter one up
        A, B, C = (x0, 0.0), (x0 + w, 0.0), (x0, h)
        cv.region([A, B, C], color="accent", edge="accent")
        cv.right_angle(A, B, C)
        cv.label((x0 + w / 2, 0), frac(b), pos="below", size="footnotesize")
        cv.label((x0, h / 2), frac(a), pos="left", size="footnotesize")
        cv.label((x0 + w / 2, h / 2), frac(c), pos="above right", size="footnotesize")
        cv.text((x0 + w * 0.22, h * 0.28), f"area {n}", pos="center", size="footnotesize")
        s = r",\ ".join(rf"\big({frac(q)}\big)^2" for q in sq)
        cv.label((x0 + w / 2, -1.6), s, pos="center", size="footnotesize")
        x0 += w + GAP
