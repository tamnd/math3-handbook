"""S8, Chapter 10, fig:chc-opening, fig:chc-line, fig:chc-spinners, fig:chc-unequal and fig:chc-bags.

fig:chc-opening: the six faces of a die; Kim wins on a 6, Ben wins on 1, 2, 3, 4 or 5.
fig:chc-line: the chance line from "impossible" to "certain", with five events of a die and a coin at 0, 1/6, 1/2,
5/6 and 1.
fig:chc-spinners: three spinners with equal parts: (a) 1 blue and 1 red; (b) 1 blue and 3 red; (c) 2 blue, 3 red and
1 orange.
fig:chc-unequal: a spinner with 3 parts that are not equal: blue is a half, red and orange are a quarter each.
fig:chc-bags: bag A has 2 red and 3 blue counters; bag B has 3 red and 7 blue counters.

Method: each chance is an exact Fraction of the ways, and check() tests the ones that the text quotes.
"""
from fractions import Fraction

from mhb.figlib import FULL, figure
from mhb.figlib.school import die, kid

from s8kit_chc import FILL, bag, check, line, spinner


ALT_CHC_OPENING = ("Six dice faces in a row, showing 1 to 6 spots. A brace over the first five faces says Ben wins, "
                   "and a short brace over the last face, the 6, says Kim wins.")


@figure("s8-chc-opening", size=(FULL, 1.6), alt=ALT_CHC_OPENING)
def opening(c):
    kid(c, "normalsize")
    s, step = 0.8, 1.0
    for n in range(1, 7):
        die(c, n, at=((n - 1) * step, 0), size=s)
    c.brace((-0.4, 0.55), (4 * step + 0.4, 0.55), "")
    c.text((2 * step, 0.95), "Ben wins", pos="above", size="normalsize")
    c.brace((5 * step - 0.4, 0.55), (5 * step + 0.4, 0.55), "")
    c.text((5 * step, 0.95), "Kim wins", pos="above", size="normalsize")
    check("Ben", Fraction(5, 6), Fraction(5, 6))


ALT_CHC_LINE = ("A line from impossible at the left end to certain at the right end, with marks for unlikely, even "
                "chance and likely in between. Five dots are lettered above it: A at impossible, B before unlikely, "
                "C at even chance, D just after likely and E at certain.")


@figure("s8-chc-line", size=(FULL, 1.5), alt=ALT_CHC_LINE)
def chance_line(c):
    kid(c, "normalsize")
    x0, x1 = 0.0, 8.0
    line(c, x0, x1, ends=False)
    marks = [("A", Fraction(0)), ("B", Fraction(1, 6)), ("C", Fraction(1, 2)), ("D", Fraction(5, 6)), ("E", Fraction(1))]
    check("B", Fraction(1, 6), Fraction(1, 6))
    for name, f in marks:
        x = x0 + (x1 - x0) * float(f)
        c.circle((x, 0), 0.09, color="ink", fill=FILL["blue"])
        c.label((x, 0.12), name, pos="above", size="normalsize", math=False, gap=2.0)


ALT_CHC_SPINNERS = ("Three round spinners side by side, each with an arrow from the centre. (a) Cut in half: one "
                    "half blue, the other red. (b) Cut into 4 quarters: 1 blue and 3 red. (c) Cut into 6 equal "
                    "slices: 2 blue, 3 red and 1 orange.")


@figure("s8-chc-spinners", size=(FULL, 1.9), panels=3, alt=ALT_CHC_SPINNERS)
def spinners(a, b, cc):
    for cv, cols, cap in ((a, ["blue", "red"], "1 blue in 2"),
                          (b, ["blue", "red", "red", "red"], "1 blue in 4"),
                          (cc, ["blue", "red", "blue", "red", "orange", "red"], "2 blue in 6")):
        kid(cv, "normalsize")
        spinner(cv, [1] * len(cols), cols, r=1.0, arrow=60)
        cv.caption = cap
    check("c", Fraction(2, 6), Fraction(1, 3))


ALT_CHC_UNEQUAL = ("A spinner with an arrow from the centre pointing into the blue part. The right half is labelled "
                   "blue, the top left quarter orange and the bottom left quarter red.")


@figure("s8-chc-unequal", size=(2.6, 1.9), alt=ALT_CHC_UNEQUAL)
def unequal(c):
    kid(c, "normalsize")
    sizes = [2, 1, 1]
    check("blue", Fraction(sizes[0], sum(sizes)), Fraction(1, 2))
    spinner(c, sizes, ["blue", "red", "orange"], words=["blue", "red", "orange"], r=1.0, arrow=-30)


ALT_CHC_BAGS = ("Two bags of round counters side by side. (a) Bag A: one row of 2 red and 3 blue counters. (b) Bag "
                "B: two rows of 5 counters, the top row 3 red and 2 blue, the bottom row 5 blue.")


@figure("s8-chc-bags", size=(4.2, 1.6), panels=2, alt=ALT_CHC_BAGS)
def bags(a, b):
    ra, rb = Fraction(2, 5), Fraction(3, 10)
    check("A beats B", ra > rb, True)
    check("A in tenths", ra, Fraction(4, 10))
    kid(a, "normalsize")
    bag(a, ["red", "red", "blue", "blue", "blue"], w=1.7, h=1.3, cols=5)
    a.caption = "bag A: 2 red, 3 blue"
    kid(b, "normalsize")
    bag(b, ["red"] * 3 + ["blue"] * 7, w=1.7, h=1.3, cols=5)
    b.caption = "bag B: 3 red, 7 blue"
