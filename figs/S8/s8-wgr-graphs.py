"""S8, Chapter 9, fig:wgr-four, fig:wgr-cut, fig:wgr-picture, fig:wgr-game and fig:wgr-practice.

fig:wgr-four: four kinds of graph and the question each one answers: a bar graph (favourite fruit: compare amounts),
a line graph (the temperature from 8 to 16 o'clock: change over time), a pie chart (how 24 children come to school:
parts of a whole) and points on a grid (the rule 2n + 1: a rule between two numbers).
fig:wgr-cut: the votes for Kim, Ben and Mai, 48, 50 and 52: (a) with a scale from 0, (b) with a scale from 46.
fig:wgr-picture: Ben's class collects 10 kg of paper and Mai's class 20 kg: (a) a box twice as tall and twice as wide
looks 4 times as big; (b) a fair picture graph, one box for each 10 kg.
fig:wgr-game: a bar graph with an uneven scale (0, 5, 10, 50, 100 at equal steps): red 10, blue 50, green 100 cars.
fig:wgr-practice: (a) a pie chart of the pets of 40 children: dog 20, cat 10, fish 5, rabbit 5; (b) the heights of
three plants, 92, 95 and 98 cm, on a scale that starts at 90.

Method: the bar heights come from the values through bars(), so a cut or uneven scale is drawn, not faked; check()
tests the ratios that the text quotes.
"""
from fractions import Fraction

from mhb.figlib import FULL, figure, tint
from mhb.figlib.school import kid

from s8kit_wgr import SLICE, bars, check, frame, line, pie


ALT_WGR_FOUR = ("Four small charts. (a) A bar graph, scale 0 to 8: apple 8, pear 5, plum 3. (b) A line graph with "
                "times 8 to 16 across and 12 to 22 up: 14, 17, 20, 21, then down to 19. (c) A pie chart with no "
                "labels: one half, one quarter and two smaller slices. (d) Five dots at 0 to 4 across, each one "
                "step higher than the last, in a straight line.")


@figure("s8-wgr-four", size=(FULL, 2.0), panels=4, share=False, alt=ALT_WGR_FOUR)
def four(a, b, c, d):
    for cv in (a, b, c, d):
        kid(cv, "footnotesize")
    bars(a, [8, 5, 3], ["apple", "pear", "plum"], w=0.45, gap=0.3, step=2, top=8, uy=0.16, fills=SLICE,
         size="scriptsize")
    a.caption = "compare amounts"
    line(b, [14, 17, 20, 21, 19], ["8", "10", "12", "14", "16"], dx=0.42, lo=12, step=2, top=22, uy=0.13,
         size="scriptsize")
    b.caption = "change over time"
    pie(c, [12, 6, 4, 2], r=0.75)
    c.caption = "parts of a whole"
    for n in range(0, 5):
        d.point((n * 0.42, (2 * n + 1) * 0.13), r=1.9, color="series1")
    d.path([(0, 0), (4.3 * 0.42, 0)], color="ink", width=0.5)
    d.path([(0, 0), (0, 9.6 * 0.13)], color="ink", width=0.5)
    for n in range(0, 5):
        d.label((n * 0.42, 0), str(n), pos="below", size="scriptsize", gap=1.5)
    d.caption = "a rule"


VOTES = [48, 50, 52]
NAMES = ["Kim", "Ben", "Mai"]


ALT_WGR_CUT = ("Two bar graphs of the same votes for Kim, Ben and Mai: 48, 50 and 52. (a) The scale goes from 0 to "
               "60 and the three bars look almost the same height. (b) The scale goes from 46 to 52, so Kim's bar "
               "is short and Mai's bar looks much taller.")


@figure("s8-wgr-cut", size=(FULL, 2.2), panels=2, share=False, alt=ALT_WGR_CUT)
def cut(a, b):
    check("Mai to Kim", Fraction(VOTES[2], VOTES[0]), Fraction(13, 12))
    check("bars from 46", Fraction(VOTES[2] - 46, VOTES[0] - 46), 3)
    kid(a, "normalsize")
    bars(a, VOTES, NAMES, w=0.6, gap=0.45, step=10, top=60, uy=0.028, fills=[SLICE[0]], size="footnotesize")
    a.caption = "the scale starts at 0"
    kid(b, "normalsize")
    bars(b, VOTES, NAMES, w=0.6, gap=0.45, lo=46, step=1, top=52, uy=0.24, fills=[SLICE[1]], size="footnotesize")
    b.caption = "the scale starts at 46"


def box(c, x, y, w, h, fill):
    """A box of paper: a front, a lid and a label strip."""
    c.polygon([(x, y), (x + w, y), (x + w, y + h), (x, y + h)], color="ink", width=0.7, fill=fill)
    c.polygon([(x - 0.06 * w, y + h), (x + 1.06 * w, y + h), (x + 1.06 * w, y + 1.18 * h),
               (x - 0.06 * w, y + 1.18 * h)], color="ink", width=0.7, fill=fill)
    c.polygon([(x + 0.25 * w, y + 0.45 * h), (x + 0.75 * w, y + 0.45 * h), (x + 0.75 * w, y + 0.7 * h),
               (x + 0.25 * w, y + 0.7 * h)], color="ink", width=0.5, fill="white")


ALT_WGR_PICTURE = ("(a) The trick: a small box labelled Ben: 10 kg beside a big box labelled Mai: 20 kg, twice as "
                   "tall and twice as wide. (b) Fair: Ben has 1 box and Mai has 2 boxes of the same size, with a "
                   "key showing one box = 10 kg.")


@figure("s8-wgr-picture", size=(FULL, 2.3), panels=2, alt=ALT_WGR_PICTURE)
def picture(a, b):
    kg = {"Ben": 10, "Mai": 20}
    k = Fraction(kg["Mai"], kg["Ben"])
    check("area of the big box", k * k, 4)
    s = 0.7
    kid(a, "normalsize")
    box(a, 0, 0, s, s, SLICE[0])
    box(a, 1.3, 0, 2 * s, 2 * s, SLICE[0])
    for x, w, nm in ((0, s, "Ben"), (1.3, 2 * s, "Mai")):
        a.text((x + w / 2, 0), f"{nm}: {kg[nm]} kg", pos="below", size="footnotesize")
    a.path([(-0.4, 0), (3.2, 0)], color="ink", width=0.5)
    a.caption = "the trick"
    kid(b, "normalsize")
    for row, nm in enumerate(("Mai", "Ben")):
        y = row * 1.05
        b.text((-0.2, y + 0.4 * s), nm, pos="left", size="footnotesize")
        for j in range(kg[nm] // 10):
            box(b, j * (s + 0.3), y, s, s, SLICE[0])
    box(b, 2.2, 0.15, 0.32, 0.32, SLICE[0])
    b.text((2.6, 0.32), r"$= 10$ kg", pos="right", size="footnotesize")
    b.caption = "fair: one box for each 10 kg"


ALT_WGR_GAME = ("A bar graph of cars, with bars red, blue and green. The scale marks 0, 5, 10, 50 and 100 are "
                "evenly spaced. The red bar reaches 10, the blue bar 50 and the green bar 100. Each bar has the "
                "colour that it names.")


# Each bar is drawn in the colour that it names: series 5 is red, series 1 blue and series 3 green.
GAME = [tint(s, 0.55) for s in ("series5", "series1", "series3")]


@figure("s8-wgr-game", size=(3.2, 2.2), alt=ALT_WGR_GAME)
def game(c):
    kid(c, "normalsize")
    h = 0.42
    ticks = [(0, 0), (5, h), (10, 2 * h), (50, 3 * h), (100, 4 * h)]
    cars = [10, 50, 100]
    mids, right = bars(c, cars, ["red", "blue", "green"], w=0.6, gap=0.45, ticks=ticks, fills=GAME,
                       size="footnotesize")
    check("blue to red", Fraction(cars[1], cars[0]), 5)
    c.text((-0.55, 4 * h + 0.35), "cars", pos="above", size="footnotesize")


ALT_WGR_PRACTICE = ("(a) A pie chart of the pets of 40 children, with no numbers: dog fills the right half, cat the "
                    "bottom left quarter, and fish and rabbit split the top left quarter into two equal slices. (b) "
                    "A bar graph of the heights of three plants in cm, scale from 90 to 100: A 92, B 95, C 98.")


@figure("s8-wgr-practice", size=(FULL, 2.3), panels=2, share=False, alt=ALT_WGR_PRACTICE)
def practice(a, b):
    pets = [20, 10, 5, 5]
    check("pets", sum(pets), 40)
    kid(a, "normalsize")
    pie(a, pets, labels=["dog", "cat", "fish", "rabbit"], r=1.05, size="footnotesize", inner=0.6)
    a.caption = "the pets of 40 children"
    kid(b, "normalsize")
    bars(b, [92, 95, 98], ["A", "B", "C"], w=0.6, gap=0.5, lo=90, step=2, top=100, uy=0.16, fills=[SLICE[2]],
         size="footnotesize")
    b.text((-0.5, 10 * 0.16 + 0.35), "cm", pos="above", size="footnotesize")
    b.caption = "the heights of three plants"
