"""N6, Chapter 6, fig:mct-fatou. A sequence that takes turns between two squares.

f_n = 1_[0, 1] for odd n and 1_[1, 2] for even n. Each has integral 1. The lower limit is 1 only at the point 1,
where the squares meet, and 0 elsewhere.

The program checks the lower limit on a grid.
"""

from mhb.figlib import FULL, figure


def fn(n, x):
    return 1.0 if (0 <= x <= 1 if n % 2 else 1 <= x <= 2) else 0.0


for i in range(0, 2001):
    x = i / 1000
    low = min(fn(n, x) for n in range(1, 3))
    assert low == (1.0 if x == 1 else 0.0)

ALT = ("Two unit squares side by side on the x axis, the left one over the interval from 0 to 1 and the right one "
       "over the interval from 1 to 2, in two colours and labelled odd n and even n. A dot marks the point where they "
       "meet at height 1, and a thick line on the x axis shows the lower limit, which is 0.")


@figure("n6-mct-fatou", size=(FULL * 0.7, 1.9), aspect="auto", alt=ALT)
def fatou(p):
    p.axes(0, 2.4, 0, 1.5, xlabel="x", ylabel="", xticks=[1, 2], yticks=[1], over=0.2)
    p.path([(0, 0), (0, 1), (1, 1), (1, 0)], color="series1", width=1.2)
    p.path([(1, 0), (1, 1), (2, 1), (2, 0)], color="series2", width=1.2, dash="dashed")
    p.label((0.5, 1), r"f_n,\ n \text{ odd}", pos="above", size="footnotesize", color="series1")
    p.label((1.5, 1), r"f_n,\ n \text{ even}", pos="above", size="footnotesize", color="series2")
    p.path([(0, 0), (2.2, 0)], color="ink", width=2.0)
    p.point((1, 1))
    p.label((1.7, 0), r"\liminf f_n", pos="above", size="footnotesize")
