"""S22, Chapter 3, fig:sdv-opening (index.md).

The waiting times before 299 eruptions of the Old Faithful geyser in August 1985 (Azzalini and Bowman 1990), in
classes of 5 minutes on a density scale. Dashed lines mark the mean 72.3 minutes and the mean plus and minus one
standard deviation, 58.4 and 86.2 minutes. 178 of the 299 waits (59.5%) lie strictly between these two lines.
"""
from math import sqrt

from mhb.figlib import FULL, figure

from s22_dst_draw import WAIT, bars, density

E = list(range(40, 115, 5))
H = density(WAIT, E)
N = len(WAIT)
M = sum(WAIT) / N
SD = sqrt(sum((x - M) ** 2 for x in WAIT) / N)
IN = sum(1 for x in WAIT if abs(x - M) < SD)
assert abs(M - 72.31) < 0.01 and abs(SD - 13.87) < 0.005 and IN == 178 and round(100 * IN / N, 1) == 59.5


@figure("s22-sdv-opening", size=(FULL, 2.3), aspect="auto", alt="A histogram of 299 waiting times of a geyser, from 40 to 110 minutes, with two peaks. A dashed line marks the mean, 72.3 minutes, and two more dashed lines mark 58.4 and 86.2 minutes, one standard deviation below and above the mean. A double arrow between them is labelled one SD on each side.")
def opening(c):
    c.axes(38, 112, 0, 4.4, xlabel="", ylabel="", xticks=list(range(40, 111, 10)),
           yticks=[1, 2, 3], origin=(38, 0), zero="")
    bars(c, E, H)
    for x in (M - SD, M, M + SD):
        c.segment((x, 0), (x, 3.85), color="ink", dash="dashed", width=0.9)
    c.arrow((M, 3.95), (M - SD, 3.95), color="ink")
    c.arrow((M, 3.95), (M + SD, 3.95), color="ink")
    c.text((M - SD, 3.95), "58.4", pos="left", size="footnotesize")
    c.text((M + SD, 3.95), "86.2", pos="right", size="footnotesize")
    c.text((M, 0.1), "mean 72.3", pos="above right", size="footnotesize", halo=True)
    c.text((38, 4.45), r"\% per minute", pos="above right", size="footnotesize")
    c.text((112.3, 0.15), "minutes", pos="above left", size="footnotesize")
