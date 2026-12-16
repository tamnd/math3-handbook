"""D2, Chapter 6, fig:tfm-coins. The ways to pay 10 with coins of 1, 2 and 5 as lattice points.

The method: the program lists the points (e2, e5) with 2 e2 + 5 e5 <= 10, checks that there are 10 of them and that
this is the coefficient of x^10 in 1/((1 - x)(1 - x^2)(1 - x^5)), and colours each point by the number 10 - 2 e2 - 5 e5
of coins of 1, grouped as 0 to 1, 2 to 4 and 5 or more.
"""

from mhb.figlib import WIDE, figure, tint

PTS = [(a, b) for b in range(3) for a in range(6) if 2 * a + 5 * b <= 10]
coef = [1] + [0] * 10
for v in (1, 2, 5):
    for n in range(v, 11):
        coef[n] += coef[n - v]
assert len(PTS) == 10 == coef[10]

ALT = ("Axes for the numbers of coins of 2, from 0 to 5, and of coins of 5, from 0 to 2. A shaded triangle lies "
       "under the line from (5, 0) to (0, 2). Ten lattice points lie in it, coloured by the number of coins of 1 "
       "they leave.")


def colour(a, b):
    ones = 10 - 2 * a - 5 * b
    return "series1" if ones <= 1 else ("series2" if ones <= 4 else "series3")


@figure("d2-tfm-coins", size=(WIDE, 2.2), alt=ALT)
def coins(c):
    c.polygon([(0, 0), (5, 0), (0, 2)], fill=tint("muted", 0.85), color=None)
    c.axes(0, 5.6, 0, 2.5, xlabel="e_2", ylabel="e_5", xticks=range(6), yticks=range(3))
    c.segment((0, 2), (5, 0), color="muted")
    c.label((3.2, 0.95), "2e_2 + 5e_5 = 10", pos="above right", color="muted", size="footnotesize")
    for a, b in PTS:
        c.point((a, b), color=colour(a, b), r=2.4)
    c.text((5.6, 2.3), "coins of 1:", pos="left", size="footnotesize")
    for i, (s, col) in enumerate([("0 or 1", "series1"), ("2 to 4", "series2"), ("5 to 10", "series3")]):
        c.point((5.8, 2.3 - 0.4 * (i + 1)), color=col, r=2.4)
        c.text((5.95, 2.3 - 0.4 * (i + 1)), s, pos="right", size="footnotesize")
