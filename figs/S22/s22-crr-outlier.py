"""S22, Chapter 6, fig:crr-outlier (04-crr-limits.md).

(a) The 12 days of fig:crr-opening, r = 0.97. (b) The same days and one more, a hot day of 34 degrees on which the
shop sold only 60 drinks; r falls to 0.47.
"""
from mhb.figlib import FULL, figure

from s22_crr_draw import DRINKS, TEMPS, corr, scatter

SY = 0.1
R0 = corr(TEMPS, DRINKS)
R1 = corr(TEMPS + [34], DRINKS + [60])
assert abs(R0 - 0.966) < 5e-4 and abs(R1 - 0.469) < 5e-4


def panel(c):
    c.axes(20, 36, 0, 15, xlabel="", ylabel="", xticks=[20, 24, 28, 32, 36],
           yticks=[SY * (v - 50) for v in (50, 100, 150, 200)], yticklabels=["50", "100", "150", "200"],
           origin=(20, 0), zero="")
    scatter(c, TEMPS, DRINKS, sy=SY, y0=50)


@figure("s22-crr-outlier", size=(FULL, 1.9), panels=2, share=False, aspect="auto", alt="Two scatter plots of temperature against drinks sold. (a) Twelve points close to a rising line, r = 0.97. (b) The same twelve points and one more at 34 degrees and 60 drinks, far below the others; r = 0.47.")
def outlier(a, b):
    panel(a)
    a.caption = "$r = 0.97$"
    panel(b)
    b.point((34, SY * (60 - 50)), color="accent", r=2.2)
    b.caption = "$r = 0.47$"
