"""T1, Chapter 5, fig:arf-divisor-lattice. The divisors of 72 = 2^3 * 3^2 as a grid.

The divisor 2^i 3^j sits at the point (i, j) for 0 <= i <= 3 and 0 <= j <= 2. A step to the right multiplies by 2 and
a step up multiplies by 3. There are (3 + 1)(2 + 1) = 12 divisors, and their sum is (1 + 2 + 4 + 8)(1 + 3 + 9) =
15 * 13 = 195: each row sums to a power of 3 times 15. The program checks both against a direct count.
"""

from mhb.figlib import figure

DIV = [d for d in range(1, 73) if 72 % d == 0]
assert len(DIV) == 12 and sum(DIV) == 195 == 15 * 13

ALT = ("A grid of twelve numbers in three rows and four columns. The bottom row is 1, 2, 4, 8, the middle row 3, 6, "
       "12, 24, the top row 9, 18, 36, 72. Horizontal arrows are labelled times 2 and vertical arrows times 3. At the "
       "right of each row is its sum: 15, 45, 135.")


@figure("t1-arf-divisor-lattice", size=(3.4, 2.0), alt=ALT)
def grid(c):
    s = 1.0
    for i in range(4):
        for j in range(3):
            d = 2 ** i * 3 ** j
            c.rounded_rect(i * s - 0.25, j * s - 0.17, i * s + 0.25, j * s + 0.17, 0.05, color="series1", width=0.5,
                           fill="white")
            c.label((i * s, j * s), str(d), pos="center", size="footnotesize")
            if i < 3:
                c.arrow((i * s + 0.27, j * s), (i * s + s - 0.27, j * s), color="muted", width=0.5)
            if j < 2:
                c.arrow((i * s, j * s + 0.19), (i * s, j * s + s - 0.19), color="muted", width=0.5)
    c.label((0.5 * s, -0.05), r"\times 2", pos="below", size="scriptsize", color="muted")
    c.label((-0.05, 0.5 * s), r"\times 3", pos="left", size="scriptsize", color="muted")
    for j in range(3):
        c.text((3 * s + 0.35, j * s), f"sum {15 * 3 ** j}", pos="right", size="scriptsize", color="series2")
