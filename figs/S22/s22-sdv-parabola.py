"""S22, Chapter 3, fig:sdv-parabola.

For the list 1, 2, 4, 7, 11, the mean square deviation Q(c) = (1/5) sum (x - c)^2 from a number c, for c from 0 to
12. It equals 13.2 + (5 - c)^2, a parabola with its lowest point 13.2 = sigma^2 at the mean 5. At the median 4 it is
14.2.
"""
from mhb.figlib import WIDE, figure

X = [1, 2, 4, 7, 11]


def Q(c):
    return sum((x - c) ** 2 for x in X) / len(X)


assert all(abs(Q(c / 10) - (13.2 + (5 - c / 10) ** 2)) < 1e-9 for c in range(0, 121))
assert abs(Q(5) - 13.2) < 1e-12 and abs(Q(4) - 14.2) < 1e-12


@figure("s22-sdv-parabola", size=(WIDE, 2.4), aspect="auto", alt="The graph of the mean square deviation Q of c for the list 1, 2, 4, 7, 11, for c from 0 to 12. It is a parabola with its lowest point 13.2 at c = 5, the mean. At the median 4 its value is 14.2.")
def parabola(c):
    c.axes(0, 12.5, 0, 64, xlabel="c", ylabel="Q(c)", xticks=[1, 2, 4, 5, 7, 11], yticks=[13.2, 30, 45, 60],
           yticklabels=["13.2", "30", "45", "60"], zero="")
    c.function(Q, 0, 12, color="accent", n=240)
    c.point((5, 13.2), color="accent")
    c.helper((5, 0), (5, 13.2))
    c.point((4, 14.2), hollow=True)
    c.text((5, 13.2), "mean", pos="below right", size="footnotesize")
    c.text((4, 14.2), "median", pos="above left", size="footnotesize")
