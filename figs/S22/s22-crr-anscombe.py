"""S22, Chapter 6, fig:crr-anscombe (04-crr-limits.md).

The four data sets of Anscombe (1973). Each has x-bar = 9, y-bar = 7.50, r = 0.816 and the least-squares line
y = 3 + 0.5x, drawn in each panel; the plots differ completely.
"""
from mhb.figlib import FULL, figure

from s22_crr_draw import ANSCOMBE, corr, lsq, mean_sd

for xs, ys in ANSCOMBE:
    assert abs(mean_sd(xs)[0] - 9) < 1e-9 and abs(mean_sd(ys)[0] - 7.5) < 5e-3
    assert abs(corr(xs, ys) - 0.816) < 1e-3
    b, a = lsq(xs, ys)
    assert abs(b - 0.5) < 1e-3 and abs(a - 3) < 5e-3
SY = 0.8


@figure("s22-crr-anscombe", size=(FULL, 1.6), panels=4, share=False, aspect="auto", alt="Four scatter plots of 11 points with the same line y = 3 + 0.5x. (a) Points scattered about the line. (b) Points on a smooth curve that rises and then falls. (c) Ten points on a straight line and one point far above it. (d) Ten points stacked at x = 8 and one point at x = 19.")
def anscombe(*panels):
    for c, (xs, ys), name in zip(panels, ANSCOMBE, ("I", "II", "III", "IV")):
        c.axes(2, 20, 2 * SY, 14 * SY, xlabel="", ylabel="", xticks=[5, 10, 15, 20],
               yticks=[SY * v for v in (4, 8, 12)], yticklabels=["4", "8", "12"], origin=(2, 2 * SY), zero="",
               over=0.5)
        c.segment((3, SY * 4.5), (20, SY * 13), color="accent", width=0.8)
        for x, y in zip(xs, ys):
            c.point((x, SY * y), r=1.5)
        c.caption = name
