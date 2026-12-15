"""S15, Chapter 1, fig:exp-halving.

Three unit squares: in the first the left half is shaded (2^-1), in the second a quarter (2^-2), in the third an
eighth (2^-3). Each part is half of the part before it.
"""
from fractions import Fraction

from mhb.figlib import WIDE, figure, style

PARTS = [(0.5, 1.0), (0.5, 0.5), (0.25, 0.5)]   # width and height of the shaded part
assert [Fraction(w).limit_denominator() * Fraction(h).limit_denominator() for w, h in PARTS] == \
    [Fraction(1, 2), Fraction(1, 4), Fraction(1, 8)]
NAMES = [r"2^{-1} = \tfrac{1}{2}", r"2^{-2} = \tfrac{1}{4}", r"2^{-3} = \tfrac{1}{8}"]


@figure("s15-exp-halving", size=(WIDE, 1.7), panels=3, alt="Three squares of side 1. In the first, the left half is shaded; in the second, the lower left quarter; in the third, the lower left eighth.")
def halving(*cs):
    for c, (w, h), name in zip(cs, PARTS, NAMES):
        c.region([(0, 0), (w, 0), (w, h), (0, h)], color="accent", k=0.55, edge="accent")
        c.polygon([(0, 0), (1, 0), (1, 1), (0, 1)], color="ink", width=style.VECTOR)
        c.caption = f"${name}$"
