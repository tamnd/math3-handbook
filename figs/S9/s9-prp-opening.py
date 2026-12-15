"""S9, Chapter 9, fig:prp-opening. Apples at 4 for each kilogram: the points (1, 4), (2, 8), (3, 12) and (5, 20) lie
on one straight line through (0, 0)."""

from mhb.figlib import FULL, figure
from _s9 import proportional_graph


@figure("s9-prp-opening", size=(FULL, 2.6), alt="A grid of mass in kilograms against price. The points (1, 4), (2, 8), (3, 12) and (5, 20) lie on a straight line from the origin.")
def opening(c):
    proportional_graph(c, [1, 2, 3, 5], 4, xmax=6, ymax=24, xstep=1, ystep=4, sx=1.3, sy=0.2,
                       xname="mass (kg)", yname="price", labels=True)
