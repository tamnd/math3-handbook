"""T8, Chapter 7, fig:dsie-newton-triangle. The monomials x^i y^j with i <= 10, j <= 6 that an index of 4/5 removes.

The program counts the pairs with i/10 + j/6 < 4/5 with integers: 25 of 77.
"""

from mhb.figlib import figure

ALL = [(i, j) for i in range(11) for j in range(7)]
GONE = [(i, j) for i, j in ALL if 6 * i + 10 * j < 48]
assert len(ALL) == 77 and len(GONE) == 25
assert [p for p in ALL if 6 * p[0] + 10 * p[1] == 48] == [(3, 3), (8, 0)]

ALT = ("A grid of 77 points with i from 0 to 10 and j from 0 to 6. A line goes from (8, 0) to (0, 4.8). The 25 points "
       "below the line are hollow, the others are filled.")


@figure("t8-dsie-newton-triangle", size=(4.6, 2.5), aspect="equal", alt=ALT)
def plot(c):
    c.view(-1.0, 15.6, -1.0, 7.6)
    c.axes(0, 10.6, 0, 6.6, xlabel="i", ylabel="j", xticks=[2, 4, 6, 8, 10], yticks=[2, 4, 6], over=0.4)
    c.region([(0, 0), (8, 0), (0, 4.8)], color="accent", edge=None)
    c.path([(8, 0), (0, 4.8)], color="accent", width=0.9)
    for p in ALL:
        if p in GONE:
            c.point(p, color="ink", hollow=True, r=1.8)
        else:
            c.point(p, color="ink", r=1.5)
    c.label((11.2, 3.0), r"\frac i{10} + \frac j6 = \frac45", pos="right", color="accent", size="footnotesize")
