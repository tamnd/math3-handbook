"""S20, Chapter 3, fig:gau-timeline (01-gau-story.md).

A time line from 1770 to 1860 at the scale of 1 unit for 10 years, a break, and the year 2006 after it. The dates
come from MacTutor (birth, death) and from Sartorius von Waltershausen 1856, pages 12 and 13 (school, class);
2006 is the article of Hayes. Each event has a thin leader line to its text, at one of three heights.
"""
from mhb.figlib import FULL, figure


def X(year):
    return (year - 1770) / 10


XB, XH = 9.6, 10.6        # the break and the place of 2006
# (x, text, height of the text, side of the text)
events = [(X(1777), "1777: Gauss is born", 1.0, "right"), (X(1786), "about 1786: the sum", 0.5, "right"),
          (X(1784), "1784: school of Büttner", -0.8, "right"), (X(1855), "1855: Gauss dies", -0.8, "left"),
          (X(1856), "1856: memoir of Sartorius", 0.5, "left"), (XH, "2006: Hayes", -0.8, "left")]
assert X(1777) == 0.7 and X(1856) == 8.6 and X(1855) < X(1856) < XB < XH


@figure("s20-gau-timeline", size=(FULL, 1.3), alt="A time line from 1770 to 1860, a break, and 2006. Above it: Gauss is born in 1777; the sum, about 1786; the memoir of Sartorius in 1856. Below it: the school of Büttner in 1784; Gauss dies in 1855; the article of Hayes in 2006.")
def timeline(c):
    c.segment((0, 0), (9.2, 0), color="ink")
    c.segment((9.2, 0), (XB - 0.15, 0), color="ink", dash="dashed")
    c.segment((XB - 0.12, -0.15), (XB - 0.02, 0.15), color="ink")
    c.segment((XB + 0.02, -0.15), (XB + 0.12, 0.15), color="ink")
    c.path([(XB + 0.15, 0), (XH + 0.5, 0)], color="ink", arrow="->")
    for y in range(1770, 1870, 10):
        c.tick((X(y), 0), (0, 1), length=2.5)
        if y in (1770, 1800, 1830, 1860):
            c.label((X(y), 0), str(y), pos="below", size="scriptsize", gap=3.0)
    for x, words, h, side in events:
        c.point((x, 0), color="accent", r=2.0)
        c.segment((x, 0), (x, h), color="muted", width=0.4)
        c.text((x, h), words, pos=side, size="scriptsize", gap=1.5)
