"""D7, Chapter 10, fig:flga-tetrahedron. Upper bounds for the Turan density of K_4^(3) by year, above the line 5/9.

The numbers are the ones of the table in the text: de Caen 1983, Chung and Lu 1999, Razborov 2010, Baber 2012, and the
preprint of Jeong and others of 2026.
"""

from math import sqrt

from mhb.figlib import figure

PROVED = [(1983, 2 / 3), (1999, (3 + sqrt(17)) / 12)]
OTHER = [(2010, 0.561666), (2012, 0.5615), (2026, 0.557789)]
LOW = 5 / 9
assert abs(PROVED[1][1] - 0.59359) < 1e-5
assert all(y > LOW for _, y in PROVED + OTHER)
ALT = ("A diagram with the years 1980 to 2030 on the horizontal axis and densities from 0.55 to 0.68 on the vertical axis. "
       "Filled points: 1983 at 0.6667 and 1999 at 0.5936. Open circles close to the horizontal line five ninths: 2010 at 0.5617, "
       "2012 at 0.5615 and 2026 at 0.5578.")


@figure("d7-flga-tetrahedron", size=(4.7, 2.5), aspect="auto", alt=ALT)
def tetrahedron(c):
    c.axes(1978, 2031, 0.55, 0.68, xlabel="", ylabel="", xticks=[1980, 1990, 2000, 2010, 2020, 2030],
           yticks=[0.55, 0.58, 0.61, 0.64, 0.67], yticklabels=["0.55", "0.58", "0.61", "0.64", "0.67"],
           origin=(1978, 0.55), zero="", over=0.006)
    c.segment((1978, LOW), (2031, LOW), color="accent", width=1.1)
    c.label((1983, LOW + 0.008), r"\tfrac59", pos="center", color="accent", size="footnotesize")
    for x, y in PROVED:
        c.point((x, y), r=2.6, color="ink")
        c.label((x + 3.6, y), f"{y:.4f}", pos="center", size="footnotesize")
    for x, y in OTHER:
        c.point((x, y), r=2.6, color="ink", hollow=True)
    for x, y, d in ((2007.5, 0.5617, 0.0075), (2014.5, 0.5615, 0.0075), (2026, 0.5578, 0.009)):
        c.label((x, y + d), f"{y:.4f}", pos="center", size="footnotesize")
