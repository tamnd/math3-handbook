"""S9, Chapter 11, fig:ivp-rects. The same graph y = 24/x, with the rectangles from 0 to three of its points:
2 by 12, 4 by 6 and 8 by 3. Each rectangle has the area 24, the product of the two quantities."""

from mhb.figlib import FULL, figure
from s9kit_ivp import inverse_graph

WORK = 24


@figure("s9-ivp-rects", size=(FULL, 2.6), panels=3, share=True, alt="Three copies of the graph of y = 24/x, each with one shaded rectangle from the origin to a point: 2 by 12, 4 by 6 and 8 by 3.")
def rects(a, b, c):
    for cv, x in zip((a, b, c), (2, 4, 8)):
        inverse_graph(cv, WORK, [x], xmax=12, ymax=14, xstep=2, ystep=2, sx=0.13, sy=0.14,
                      rects=(0,), labels=(0,))
        cv.caption = f"${x} \\times {WORK // x} = {WORK}$"
