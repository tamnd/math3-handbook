"""S8, Chapter 2, fig:grw-sticks, fig:grw-two-ways and fig:grw-double.

fig:grw-sticks: rows of 1, 2, 3 and 4 squares made of matchsticks (4, 7, 10, 13 sticks).
fig:grw-two-ways: a row of 4 squares counted two ways. (a) Lan: the first square (dark) and 3 more sticks for each
other square, 4 + 3 x 3. (b) Ben: the left stick (dark) and 3 sticks (top, bottom, right) for each square, 1 + 3 x 4.
fig:grw-double: two rows of 5 squares have 16 + 16 = 32 sticks; put end to end they share one stick (dark), so a
row of 10 squares has 31 sticks.

Method: matchstick_squares() of the kit gives back its count; the code checks it against 3 n + 1 and the two ways.
"""
from mhb.figlib import FULL, figure, tint
from mhb.figlib.school import kid

from s8kit_grw import STAY, check, matchstick_squares

S = 0.62
ALT = "white"


def rule(n):
    return 3 * n + 1


ALT_GRW_STICKS = ("Four rows of matchstick squares side by side, labelled step 1 to step 4. Step 1 is 1 square, "
                  "step 2 is 2 squares in a row, step 3 is 3 and step 4 is 4. Neighbouring squares share the stick "
                  "between them.")


@figure("s8-grw-sticks", size=(FULL, 1.5), alt=ALT_GRW_STICKS)
def sticks(c):
    kid(c)
    x = 0.0
    for n in (1, 2, 3, 4):
        got = matchstick_squares(c, n, at=(x, 0), s=S)
        check(f"sticks of step {n}", got, rule(n))
        c.text((x + n * S / 2, -0.12), f"step {n}", pos="below", size="normalsize")
        x += n * S + 0.6


ALT_GRW_TWO_WAYS = ("Two copies of a row of 4 matchstick squares. (a) Lan's way: the 4 sticks of the first square "
                    "are dark, and the other sticks come in groups of 3, one group for each other square. Under it: "
                    "4 + 3 times 3 = 13. (b) Ben's way: only the left stick is dark, and the rest come in 4 groups "
                    "of 3. Under it: 1 + 3 times 4 = 13.")


@figure("s8-grw-two-ways", size=(FULL, 1.8), panels=2, alt=ALT_GRW_TWO_WAYS)
def two_ways(a, b):
    n = 4
    kid(a)

    def lan(i, kind):
        if i == 1 or (i == 0 and kind == "up"):
            return STAY
        return ALT if i % 2 == 0 else None

    got = matchstick_squares(a, n, s=S, colour=lan)
    check("Lan's way", got, 4 + 3 * (n - 1))
    a.label((n * S / 2, -0.12), r"4 + 3 \times 3 = 13", pos="below", size="normalsize")
    a.caption = "Lan's way"

    kid(b)

    def ben(i, kind):
        if i == 0:
            return STAY
        return ALT if i % 2 == 1 else None

    got = matchstick_squares(b, n, s=S, colour=ben)
    check("Ben's way", got, 1 + 3 * n)
    b.label((n * S / 2, -0.12), r"1 + 3 \times 4 = 13", pos="below", size="normalsize")
    b.caption = "Ben's way"


ALT_GRW_DOUBLE = ("Top: two rows of 5 matchstick squares with a plus sign between them, and 32 at the right. "
                  "Bottom: one row of 10 squares, with 31 at the right. The stick in the middle of it is dark, and "
                  "an arrow points to it with the words one stick for both rows.")


@figure("s8-grw-double", size=(FULL, 2.4), alt=ALT_GRW_DOUBLE)
def double(c):
    kid(c)
    s = 0.42
    left = matchstick_squares(c, 5, at=(0, 1.2), s=s)
    right = matchstick_squares(c, 5, at=(5 * s + 0.55, 1.2), s=s)
    check("two rows of 5", left + right, 32)
    c.label((5 * s + 0.27, 1.2 + s / 2), "+", pos="center", size="large")
    c.text((10 * s + 0.65, 1.2 + s / 2), "32", pos="right", size="normalsize")

    def shared(i, kind):
        return STAY if (i == 5 and kind == "up") else None

    row = matchstick_squares(c, 10, at=(0, 0), s=s, colour=shared)
    check("a row of 10", row, rule(10))
    c.text((10 * s + 0.2, s / 2), "31", pos="right", size="normalsize")
    c.arrow((5 * s, -0.55), (5 * s, -0.08), width=0.6)
    c.text((5 * s, -0.55), "one stick for both rows", pos="below", size="normalsize")
