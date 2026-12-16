"""P2, Chapter 1, fig:desc-mean-median (02-desc-summaries.md). Squared and absolute deviations of the sleep data.

Panel (a) draws c -> sum (x_i - c)^2 for the ten sleep differences of student1908, a parabola with its least value
13.616 at the mean 1.58. Panel (b) draws c -> sum |x_i - c|, a broken line with corners at the data values and its
least value at the median 1.3. The program checks both minima on a fine grid.
"""

import numpy as np

from mhb.figlib import FULL, figure, style

X = np.array([1.2, 2.4, 1.3, 1.3, 0.0, 1.0, 1.8, 0.8, 4.6, 1.4])
C = np.linspace(-0.5, 4.0, 4501)
SQ = ((X[None, :] - C[:, None]) ** 2).sum(axis=1)
AB = np.abs(X[None, :] - C[:, None]).sum(axis=1)
assert abs(C[SQ.argmin()] - 1.58) < 1e-3 and abs(SQ.min() - 13.616) < 1e-6
assert abs(C[AB.argmin()] - 1.3) < 1e-3
ABMIN = float(np.abs(X - 1.3).sum())
assert abs(ABMIN - 7.2) < 1e-9

ALT = ("Two panels over c from -0.5 to 4. (a) An upward parabola with its lowest point at c = 1.58. (b) A broken "
       "line, convex, with corners at the data values and its lowest point at c = 1.3.")


def sq(c):
    return float(((X - c) ** 2).sum())


def ab(c):
    return float(np.abs(X - c).sum())


@figure("p2-desc-mean-median", size=(FULL, 2.0), panels=2, share=False, aspect="auto", alt=ALT)
def mean_median(a, b):
    a.axes(-0.5, 4.0, 0, 90, xlabel="c", ylabel="", xticks=[0, 1, 2, 3, 4], yticks=[20, 40, 60, 80],
           origin=(-0.5, 0), zero="", over=0.15)
    a.function(sq, -0.5, 4.0, color="accent", width=style.CURVE)
    a.helper((1.58, 0), (1.58, sq(1.58)))
    a.point((1.58, sq(1.58)), color="ink")
    a.label((1.58, sq(1.58)), r"\bar{x} = 1.58", pos="above", size="footnotesize")
    a.caption = r"$\sum_i (x_i - c)^2$"
    b.axes(-0.5, 4.0, 0, 30, xlabel="c", ylabel="", xticks=[0, 1, 2, 3, 4], yticks=[10, 20, 30],
           origin=(-0.5, 0), zero="", over=0.15)
    pts = [(-0.5, ab(-0.5))] + [(x, ab(x)) for x in sorted(set(X)) if x <= 4.0] + [(4.0, ab(4.0))]
    b.curve(pts, color="accent", width=style.CURVE)
    for x in sorted(set(X)):
        if x <= 4.0:
            b.point((x, ab(x)), color="accent", r=1.1)
    b.helper((1.3, 0), (1.3, ABMIN))
    b.point((1.3, ABMIN), color="ink")
    b.label((1.4, 3.0), r"\text{median } 1.3", pos="right", size="footnotesize")
    b.caption = r"$\sum_i \lvert x_i - c \rvert$"
