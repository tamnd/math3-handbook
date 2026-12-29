"""D15, Chapter 1, fig:mcut-survive. The bound on the survival of a minimum cut, step by step, for n = 10.

A multigraph with i groups and minimum cut k has at least ik/2 edges, so the contraction at i groups misses a fixed
minimum cut with probability at least 1 - 2/i. The program computes the eight factors for i = 10, ..., 3 and their
running products, and checks that the last product is 2/(10 * 9) = 1/45 and that each product is 2/(n(n - 1))
divided by the same expression for the groups left, the telescoping of the proof.
"""

from fractions import Fraction

from mhb.figlib import figure, style, tint

N = 10
STEPS = list(range(N, 2, -1))            # the number i of groups before each contraction
FACTOR = [1 - Fraction(2, i) for i in STEPS]
PROD = []
for f in FACTOR:
    PROD.append((PROD[-1] if PROD else Fraction(1)) * f)
assert len(STEPS) == 8 and PROD[-1] == Fraction(1, 45) == Fraction(2, N * (N - 1))
for i, p in zip(STEPS, PROD):            # after the step at i, there are i - 1 groups
    assert p == Fraction((i - 1) * (i - 2), N * (N - 1))
assert FACTOR[0] == Fraction(4, 5) and FACTOR[-1] == Fraction(1, 3)

ALT = ("A bar chart with eight pairs of bars, one pair for each contraction, labelled i = 10, 9, 8, 7, 6, 5, 4, 3 "
       "from left to right. The light bar of each pair is the factor 1 minus 2 over i; it falls from 0.8 at i = 10 to "
       "one third at i = 3. The dark bar is the product of the factors so far; it falls from 0.8 to 1/45, a bar so "
       "small that it almost sits on the axis, marked 1/45.")

LIGHT, DARK = "series1", "series2"
W = 0.34


def bar(c, x, h, color, k):
    c.polygon([(x, 0), (x + W, 0), (x + W, h), (x, h)], fill=tint(color, k), color=color, width=style.AXIS)


@figure("d15-mcut-survive", size=(4.25, 2.3), aspect="auto", alt=ALT)
def draw(c):
    c.axes(0.2, 8.8, 0, 1, xlabel="i", ylabel="", xticks=list(range(1, 9)),
           xticklabels=[str(i) for i in STEPS], yticks=[0.25, 0.5, 0.75, 1], over=0.25)
    for j, (f, p) in enumerate(zip(FACTOR, PROD)):
        x = j + 1
        bar(c, x - W, float(f), LIGHT, 0.7)
        bar(c, x, float(p), DARK, 0.2)
    c.label((8 + W / 2, float(PROD[-1])), r"\tfrac{1}{45}", pos="above", size="footnotesize", color=DARK)
    c.polygon([(5.6, 1.02), (5.85, 1.02), (5.85, 1.1), (5.6, 1.1)], fill=tint(LIGHT, 0.7), color=LIGHT,
              width=style.AXIS)
    c.text((5.95, 1.06), r"factor $1 - 2/i$", pos="right", size="footnotesize")
    c.polygon([(5.6, 0.88), (5.85, 0.88), (5.85, 0.96), (5.6, 0.96)], fill=tint(DARK, 0.2), color=DARK,
              width=style.AXIS)
    c.text((5.95, 0.92), "product so far", pos="right", size="footnotesize")
