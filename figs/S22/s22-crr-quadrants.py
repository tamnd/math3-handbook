"""S22, Chapter 6, fig:crr-quadrants (02-crr-coefficient.md).

The drinks data of fig:crr-opening with the lines x = 28.5 and y = 139.3 through the point of the means. In the
upper right and lower left parts, both deviations have the same sign and the product of the z-scores is positive.
Here 10 of the 12 points lie there.
"""
from mhb.figlib import FULL, figure

from s22_crr_draw import DRINKS, TEMPS, mean_sd, scatter

SY = 0.1
MX, _ = mean_sd(TEMPS)
MY, _ = mean_sd(DRINKS)
SAME = sum(1 for x, y in zip(TEMPS, DRINKS) if (x - MX) * (y - MY) > 0)
assert SAME == 10, SAME


@figure("s22-crr-quadrants", size=(FULL * 0.6, 2.2), aspect="auto", alt="The 12 points of the drinks data with a dashed vertical line at the mean temperature and a dashed horizontal line at the mean number of drinks. The four parts are marked plus in the upper right and lower left and minus in the other two. Ten points lie in the plus parts.")
def quadrants(c):
    c.axes(20, 36, 0, 12, xlabel="", ylabel="", xticks=[20, 24, 28, 32, 36],
           yticks=[SY * (v - 80) for v in (80, 120, 160, 200)], yticklabels=["80", "120", "160", "200"],
           origin=(20, 0), zero="")
    c.helper((MX, 0), (MX, 12))
    c.helper((20, SY * (MY - 80)), (36, SY * (MY - 80)))
    for x, y, s in ((31, 11.3, "+"), (26, 0.8, "+"), (23, 11, "-"), (34, 1.0, "-")):
        c.label((x, y), s, pos="center", size="large", color="accent")
    scatter(c, TEMPS, DRINKS, sy=SY, y0=80)
    c.label((MX, 12), r"\bar{x}", pos="above", size="footnotesize")
    c.label((36, SY * (MY - 80)), r"\bar{y}", pos="right", size="footnotesize")
