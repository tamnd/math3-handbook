"""N3, Chapter 2, fig:mtop-relative-open.

The space Y = [0, 1] inside the line. The open interval (-1, 1) of the line meets Y in [0, 1), so [0, 1) is open in
Y. The ball of Y about 0 of radius 1/2 is [0, 1/2), the trace of the ball (-1/2, 1/2) of the line.

The method: the program computes both traces on a fine sample of Y.
"""

import numpy as np

from mhb.figlib import FILL, FULL, figure

Y = np.linspace(0, 1, 1001)
tr = Y[(Y > -1) & (Y < 1)]
assert tr.min() == 0 and tr.max() < 1
ball = Y[np.abs(Y) < 0.5]
assert ball.min() == 0 and ball.max() < 0.5
ALT = ("A number line from -1 to 1.5. The space Y = [0, 1] is a thick grey segment with filled ends. Above the line, "
       "a dashed open interval from -1 to 1 with hollow ends. On Y, the part from 0, filled, to 1, hollow, is drawn "
       "in colour: the trace [0, 1). Below the line, a shorter coloured piece from 0 to 1/2 marks the ball of Y "
       "about 0, next to a dashed interval from -1/2 to 1/2.")


@figure("n3-mtop-relative-open", size=(FULL, 1.5), alt=ALT)
def relopen(c):
    c.view(-1.4, 1.8, -1.0, 0.9)
    c.number_line(-1, 1.5, step=0.5, labels=True, over=0.2)
    c.segment((0, 0), (1, 0), color="muted", width=3.2, layer=FILL)  # under the line, so the line shows
    c.segment((-1, 0.45), (1, 0.45), color="ink", width=0.7, dash="dashed")
    c.point((-1, 0.45), color="ink", hollow=True)
    c.point((1, 0.45), color="ink", hollow=True)
    c.label((-0.5, 0.45), "(-1, 1)", pos="above", size="footnotesize")
    c.segment((0, 0), (1, 0), color="series1", width=1.6, layer=FILL)
    c.point((0, 0), color="series1")
    c.point((1, 0), color="series1", hollow=True)
    c.label((0.5, 0), "[0, 1)", pos="above", size="footnotesize", color="series1")
    c.segment((-0.5, -0.55), (0.5, -0.55), color="ink", width=0.7, dash="dashed")
    c.segment((0, -0.55), (0.5, -0.55), color="series2", width=1.8)
    c.point((0, -0.55), color="series2")
    c.point((0.5, -0.55), color="series2", hollow=True)
    c.label((1.1, -0.55), r"B_Y(0, \tfrac12)", pos="center", size="footnotesize", color="series2")
