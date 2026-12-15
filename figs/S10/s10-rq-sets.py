"""S10, Chapter 9, fig:rq-sets. The whole numbers inside the integers inside the rational numbers, as three nested
boxes, with examples of numbers in each part."""

from fractions import Fraction

from mhb.figlib import FULL, figure, tint

W, H = 5.0, 3.0
BOX = [
    ("rational numbers", 0.0, 0.0, W, H, 0.92),
    ("integers", 0.25, 0.22, 3.55, 2.35, 0.84),
    ("whole numbers", 0.5, 0.44, 2.0, 1.75, 0.72),
]
WHOLE = [(0.85, 1.0, "0"), (1.25, 1.0, "1"), (1.65, 1.0, "2"), (1.0, 0.65, "7"), (1.55, 0.65, "120")]
INTS = [(2.6, 1.45, "-1"), (3.2, 1.45, "-5"), (2.9, 0.85, "-40")]
RATS = [(4.4, 2.45, r"-\tfrac{3}{4}"), (4.4, 1.85, "2.5"), (4.4, 1.25, r"\tfrac{1}{3}"), (4.4, 0.65, "-1.5"),
        (2.4, 2.68, r"-\tfrac{7}{2}"), (3.2, 2.68, "0.01")]


@figure("s10-rq-sets", size=(FULL * 0.85, 3.0), alt="Three nested boxes. The outer box is the rational numbers, with minus three quarters, 2.5, one third, -1.5, minus seven halves and 0.01. Inside it the box of the integers holds -1, -5 and -40. Inside that the box of the whole numbers holds 0, 1, 2, 7 and 120.")
def sets(c):
    assert Fraction(5, 2) == Fraction("2.5") and Fraction(-3, 2) == Fraction("-1.5")
    for name, x0, y0, x1, y1, t in BOX:
        c.rounded_rect(x0, y0, x1, y1, r=0.18, color="accent", width=0.9, fill=tint("accent", t))
        c.text((x0 + 0.1, y1 - 0.06), name, pos="below right", size="footnotesize")
    for x, y, s in WHOLE + INTS + RATS:
        c.label((x, y), s, pos="center", size="small")
