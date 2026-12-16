"""S22, Chapter 2, fig:dst-opening (index.md).

The waiting times before 299 eruptions of the Old Faithful geyser in August 1985 (Azzalini and Bowman 1990), in
classes of 5 minutes from 40 to 110, on a density scale in percent per minute. The mean 72.3 minutes is marked. The
histogram has two peaks, at 50 to 55 and at 75 to 80 minutes.
"""
from mhb.figlib import FULL, figure

from s22_dst_draw import WAIT, bars, counts, density

E = list(range(40, 115, 5))
C = counts(WAIT, E)
assert C == [1, 15, 38, 22, 16, 16, 26, 55, 50, 40, 16, 3, 0, 1]
H = density(WAIT, E)
MEAN = sum(WAIT) / len(WAIT)
assert abs(MEAN - 72.31) < 0.005
assert abs(sum(5 * h for h in H) - 100) < 1e-9


@figure("s22-dst-opening", size=(FULL, 2.2), aspect="auto", alt="A histogram of 299 waiting times of a geyser, from 40 to 110 minutes. It has two peaks: a lower one at 50 to 55 minutes and a higher one at 75 to 80 minutes, with a dip near 60 to 70 minutes. A dashed line marks the mean, 72.3 minutes.")
def opening(c):
    c.axes(38, 112, 0, 4.0, xlabel="", ylabel="", xticks=list(range(40, 111, 10)),
           yticks=[1, 2, 3], origin=(38, 0), zero="")
    bars(c, E, H)
    c.segment((MEAN, 0), (MEAN, 3.9), color="ink", dash="dashed", width=0.9)
    c.text((MEAN, 3.9), "mean 72.3", pos="above", size="footnotesize")
    c.text((38, 4.35), r"\% per minute", pos="above right", size="footnotesize")
    c.text((112.3, 0.15), "minutes", pos="above left", size="footnotesize")
