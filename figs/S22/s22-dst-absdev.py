"""S22, Chapter 2, fig:dst-absdev.

For the list 1, 2, 4, 7, 11, the sum S(c) of the distances |x - c| from the values to a number c, for c from 0 to
12. The graph is made of line pieces with corners at the data. It is smallest at the median 4, where S = 15; at the
mean 5 it is 16.
"""
from mhb.figlib import WIDE, figure

X = [1, 2, 4, 7, 11]


def S(c):
    return sum(abs(x - c) for x in X)


assert S(4) == 15 and S(5) == 16 and min(S(c / 100) for c in range(0, 1201)) == 15


@figure("s22-dst-absdev", size=(WIDE, 2.4), aspect="auto", alt="The graph of the sum of distances S of c for the list 1, 2, 4, 7, 11, for c from 0 to 12. It falls in straight pieces to its lowest point 15 at c = 4, the median, and rises again. At the mean 5 its value is 16.")
def absdev(c):
    c.axes(0, 12.5, 0, 46, xlabel="c", ylabel="S(c)", xticks=[1, 2, 4, 5, 7, 11], yticks=[15, 20, 30, 40],
           zero="")
    c.function(S, 0, 12, color="accent", n=240)
    c.point((4, 15), color="accent")
    c.helper((4, 0), (4, 15))
    c.point((5, 16), hollow=True)
    c.text((4, 15), "median", pos="below left", size="footnotesize")
    c.text((5, 16), "mean", pos="below right", size="footnotesize")
