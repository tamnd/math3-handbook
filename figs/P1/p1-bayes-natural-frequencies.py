"""P1, Chapter 2, fig:cp-natural-frequencies. A screening test on 1000 people, drawn as 1000 squares.

Two people in a hundred are sick, the test finds 95 percent of them, and it gives a false alarm for 5 percent of the
healthy people. The squares are filled in reading order: the one sick person with a negative test, the 19 sick
people with a positive test, the 49 healthy people with a positive test, and the 931 healthy people with a negative
test. Sick people are in the accent colour, and a positive test has a dark outline. The program computes the four
counts from the rates and checks that 19 of the 68 positive tests are true.
"""

from fractions import Fraction

from mhb.figlib import FULL, figure, style, tint

N = 1000
sick = N * 2 // 100
sick_pos = round(sick * Fraction(95, 100))
healthy = N - sick
healthy_pos = round(healthy * Fraction(5, 100))
assert (sick, sick_pos, healthy_pos) == (20, 19, 49)
assert Fraction(sick_pos, sick_pos + healthy_pos) == Fraction(19, 68)

GROUPS = [(sick - sick_pos, True, False), (sick_pos, True, True), (healthy_pos, False, True),
          (healthy - healthy_pos, False, False)]
COLS, ROWS = 40, 25
assert COLS * ROWS == N == sum(g[0] for g in GROUPS)

ALT = ("A grid of 1000 small squares, 40 across and 25 down. The first 20 squares are filled in the accent colour: "
       "the sick people. Of these, 19 have a dark outline, and so do the next 49 white squares: 68 positive tests in "
       "all. The other 931 squares are plain. A key on the right gives the four counts.")


def cell(c, k, fill, positive):
    x, y = k % COLS, -(k // COLS)
    g = 0.12
    c.polygon([(x + g, y - g), (x + 1 - g, y - g), (x + 1 - g, y - 1 + g), (x + g, y - 1 + g)],
              fill=tint("accent", 0.35) if fill else "white", color="ink" if positive else "light",
              width=style.VECTOR if positive else style.GRID)


@figure("p1-bayes-natural-frequencies", size=(FULL, 2.55), alt=ALT)
def frequencies(c):
    k = 0
    for count, is_sick, positive in GROUPS:
        for _ in range(count):
            cell(c, k, is_sick, positive)
            k += 1
    x0 = COLS + 1.5
    rows = [("sick, test negative", 1, True, False), ("sick, test positive", 19, True, True),
            ("healthy, test positive", 49, False, True), ("healthy, test negative", 931, False, False)]
    for i, (words, count, is_sick, positive) in enumerate(rows):
        y = -2 - 2.2 * i
        g = 0.12
        c.polygon([(x0 + g, y + 0.5 - g), (x0 + 1 - g, y + 0.5 - g), (x0 + 1 - g, y - 0.5 + g), (x0 + g, y - 0.5 + g)],
                  fill=tint("accent", 0.35) if is_sick else "white", color="ink" if positive else "light",
                  width=style.VECTOR if positive else style.GRID)
        c.text((x0 + 1.5, y), f"{count} {words}", pos="right", size="footnotesize")
    c.text((x0 + 0.2, -12.5), "positive: 19 + 49 = 68", pos="right", size="footnotesize")
    c.text((x0 + 0.2, -14.3), "sick among them: 19", pos="right", size="footnotesize", color="accent")
