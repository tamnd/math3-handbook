"""S22, Chapter 5, fig:zsc-scale (01-zsc-scores.md).

Eight invented scores 45, 55, 55, 55, 60, 60, 70, 80 with mean 60 and SD 10, on the scale of points and, below it, on
the scale of z-scores, where 60 is 0 and each step of 10 points is one unit.
"""
from mhb.figlib import FULL, figure

from s22_zsc_draw import dots, mean_sd

S = [45, 55, 55, 55, 60, 60, 70, 80]
assert mean_sd(S) == (60, 10)
Y2 = -1.6


@figure("s22-zsc-scale", size=(FULL, 1.5), aspect="auto", alt="A dot plot of eight scores above a scale of points from 40 to 80. Below it a second scale shows the z-scores from minus 2 to 2, so that 40 is under minus 2, 50 under minus 1, 60 under 0, 70 under 1 and 80 under 2.")
def scale(c):
    for y in (0, Y2):
        c.segment((37, y), (84, y), color="ink", width=0.6, arrow="<->")
    for x in range(40, 81, 10):
        c.tick((x, 0))
        c.label((x, 0), str(x), pos="below", size="footnotesize", gap=3)
        c.tick((x, Y2))
        c.label((x, Y2), str((x - 60) // 10), pos="below", size="footnotesize", gap=3)
        c.helper((x, -0.55), (x, Y2 + 0.1))
    dots(c, S, 0.35, 0.45)
    c.text((86, 0), "points", pos="right", size="footnotesize")
    c.text((86, Y2), "z-score", pos="right", size="footnotesize")
