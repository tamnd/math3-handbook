"""A4, Chapter 3, fig:idom-tower. Three domains inside their fields of fractions.

Each column climbs from a domain to its field of fractions: Z inside Z_(3) inside Q, Z[i] inside Q(i), and F[x]
inside F(x). Each ring is a box with one element that is new in it: 1/2 is in Z_(3) and not in Z, and 1/3 is in Q and
not in Z_(3). The program checks the claims on denominators with Python fractions.
"""

from fractions import Fraction

from mhb.figlib import FULL, figure, style, tint


def in_z3(q):
    return q.denominator % 3 != 0


assert in_z3(Fraction(1, 2)) and not Fraction(1, 2).denominator == 1 and not in_z3(Fraction(1, 3))

COLS = [
    [(r"\mathbb{Z}", "7"), (r"\mathbb{Z}_{(3)}", r"\tfrac{1}{2}"), (r"\mathbb{Q}", r"\tfrac{1}{3}")],
    [(r"\mathbb{Z}[i]", "1+i"), (r"\mathbb{Q}(i)", r"\tfrac{1+i}{2}")],
    [(r"F[x]", "x^2+1"), (r"F(x)", r"\tfrac{1}{x}")],
]

ALT = ("Three columns of boxes joined by upward arrows, each from a ring to a larger ring that contains it. First column: Z with the element "
       "7, then Z_(3) with 1/2, then Q with 1/3. Second column: Z[i] with 1 + i, then Q(i) with (1 + i)/2. Third "
       "column: F[x] with x² + 1, then F(x) with 1/x. The top box of each column is shaded: it is the field of "
       "fractions.")


@figure("a4-idom-tower", size=(FULL, 2.3), alt=ALT)
def tower(c):
    bw, bh, dy = 1.25, 0.5, 0.95
    for i, col in enumerate(COLS):
        x = i * 1.85
        for j, (ring, elem) in enumerate(col):
            y = j * dy
            top = j == len(col) - 1
            c.rounded_rect(x, y, x + bw, y + bh, 0.08, color="ink", width=style.CTRL,
                           fill=tint("accent", 0.75) if top else tint("ink", 0.96))
            c.label((x + 0.32, y + bh / 2), ring, pos="center", size="footnotesize")
            c.label((x + 0.9, y + bh / 2), elem, pos="center", size="scriptsize", color="ink")
            if j:
                c.arrow((x + bw / 2, y - dy + bh + 0.04), (x + bw / 2, y - 0.04), color="muted", width=style.CTRL)
