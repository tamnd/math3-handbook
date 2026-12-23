"""P8, Chapter 2, fig:rvd-angles. The angle between two independent random directions for n = 3, 30, 300.

The density of the angle a is proportional to sin(a)^(n - 2). It is drawn for angles in degrees, so its integral over
[0, 180] is 1. The program checks the probabilities 0.17, 0.65 and 0.997 of an angle between 80 and 100 degrees.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure

D = np.linspace(0, 180, 180001)


def norm(n):
    return float(np.trapezoid(np.sin(np.radians(D)) ** (n - 2), D))


NORM = {n: norm(n) for n in (3, 30, 300)}
MID = np.linspace(80, 100, 20001)
for n, p, tol in ((3, 0.17, 0.005), (30, 0.65, 0.005), (300, 0.997, 0.0006)):
    assert math.isclose(np.trapezoid(np.sin(np.radians(MID)) ** (n - 2), MID) / NORM[n], p, abs_tol=tol)

ALT = ("Three curves over the angles from 0 to 180 degrees, all with the maximum at 90 degrees. The curve for n = 3 is "
       "a flat arch, the one for n = 30 is a bell between 50 and 130 degrees, and the one for n = 300 is a narrow "
       "peak between 80 and 100 degrees.")


@figure("p8-rvd-angles", size=(FULL, 2.0), aspect="auto", alt=ALT)
def angles(c):
    c.axes(0, 190, 0, 0.13, xlabel=r"\alpha", ylabel="", xticks=[30, 60, 80, 100, 120, 150, 180], yticks=[0.05, 0.1],
           over=0.03)
    for x in (80, 100):
        c.helper((x, 0), (x, 0.125))
    for n, col in ((3, "series1"), (30, "series2"), (300, "series3")):
        xs = np.unique(np.concatenate([np.linspace(0, 180, 121), np.linspace(70, 110, 121)]))
        ys = np.sin(np.radians(xs)) ** (n - 2) / NORM[n]
        c.curve([(float(x), float(y)) for x, y in zip(xs, ys)], color=col, width=1.0)
    c.label((45, 0.0062), "n = 3", pos="above left", color="series1", size="footnotesize")
    c.label((75, 0.0155), "n = 30", pos="above left", color="series2", size="footnotesize")
    c.label((101, 0.105), "n = 300", pos="right", color="series3", size="footnotesize")
