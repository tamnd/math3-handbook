"""S22, Chapter 6, fig:crr-opening (index.md).

Invented data: the highest temperature and the number of cold drinks sold by a shop on 12 days. The points rise
from left to right and lie close to a line; r = 0.97.
"""
from mhb.figlib import FULL, figure

from s22_crr_draw import DRINKS, TEMPS, corr, scatter

SY = 0.1
assert abs(corr(TEMPS, DRINKS) - 0.966) < 5e-4


@figure("s22-crr-opening", size=(FULL * 0.6, 2.2), aspect="auto", alt="A scatter plot of 12 points, temperature from 22 to 35 degrees across and cold drinks sold from 95 to 190 up. The points rise from left to right and lie close to a straight line.")
def opening(c):
    c.axes(20, 36, 0, 12, xlabel="^\\circ C", ylabel="", xticks=[20, 24, 28, 32, 36],
           yticks=[SY * (v - 80) for v in (80, 120, 160, 200)], yticklabels=["80", "120", "160", "200"],
           origin=(20, 0), zero="")
    scatter(c, TEMPS, DRINKS, sy=SY, y0=80)
    c.text((20, 12.6), "drinks", pos="right", size="footnotesize")
