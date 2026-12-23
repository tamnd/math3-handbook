"""T5, Chapter 6, fig:lunr-mass. The terms q^(-(d - n + 1)) of Serre's mass formula as stacked boxes.

For p dividing n the numbers of subfields with each d are those of the text: 2 and 4 for the ramified quadratic extensions
of Q_2 with d = 2 and 3, and 6, 6 and 9 for the cubic extensions of Q_3 with d = 3, 4 and 5. The program checks the sums.
"""

from fractions import Fraction

from mhb.figlib import FULL, figure, tint

COLUMNS = [(2, 2, [(2, 2), (3, 4)]), (3, 2, [(1, 2)]), (2, 3, [(2, 3)]), (3, 3, [(3, 6), (4, 6), (5, 9)]), (5, 3, [(2, 3)])]
for q, n, parts in COLUMNS:
    assert sum(m * Fraction(1, q ** (d - n + 1)) for d, m in parts) == n
W = 1.5
X = [0.0, 3.9, 6.9, 9.2, 13.1]

ALT = ("Five columns of boxes. For degree 2 over Q_2 there are two boxes of height 1/2 and four of height 1/4, "
       "and over Q_3 two boxes of height 1. Both columns have the height 2. For degree 3 over Q_2 and over Q_5 "
       "there are three boxes of height 1. Over Q_3 there are six of height 1/3, six of height 1/9 and nine of "
       "height 1/27. These three columns have the height 3.")


@figure("t5-lunr-mass", size=(FULL, 2.9), aspect="auto", alt=ALT)
def plot(c):
    c.view(-0.9, 15.0, -0.85, 3.45)
    c.segment((-0.35, 0), (14.8, 0), color="ink", width=0.8)
    for y in (1, 2, 3):
        c.segment((-0.35, y), (14.8, y), color="light", width=0.5)
    for y in (0, 1, 2, 3):
        c.label((-0.45, y), str(y), pos="left", size="scriptsize", color="muted")
    for x, (q, n, parts) in zip(X, COLUMNS):
        y = Fraction(0)
        for i, (d, m) in enumerate(parts):
            h = Fraction(1, q ** (d - n + 1))
            low = y
            for _ in range(m):
                box = [(x, float(y)), (x + W, float(y)), (x + W, float(y + h)), (x, float(y + h))]
                c.polygon(box, color="ink", width=0.5,
                          fill=tint("accent", 0.55 + 0.18 * i))
                y += h
            if h < 1:
                mid = float(low + y) / 2
                mid += 0.22 if mid == int(mid) else 0  # keep the label off the grid line
                c.label((x + W + 0.05, mid), rf"{m} \cdot \frac1{{{h.denominator}}}", pos="right",
                        size="scriptsize")
        assert y == n
        c.label((x + W / 2, -0.25), rf"\mathbb{{Q}}_{q}", pos="center", size="footnotesize", gap=0)
        c.label((x + W / 2, -0.62), f"n = {n}", pos="center", size="scriptsize", color="muted", gap=0)
