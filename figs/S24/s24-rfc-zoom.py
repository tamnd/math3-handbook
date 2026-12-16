"""S24, Chapter 12, fig:rfc-zoom (04-rfc-approximation.md).

Zooming in on y = e^x at (0, 1), with the line y = 1 + x. In the window of half-width 1 the curve and the line are
apart at the ends (e - 2 = 0.72 at x = 1). In the window of half-width 0.3 the gap at the end is 0.05, and in the
window of half-width 0.1 it is 0.005: the curve looks like the line. Each window is drawn at the same size, so the
gap, compared with the window, shrinks like the half-width.
"""
import math

from mhb.figlib import FULL, figure

W = (1.0, 0.3, 0.1)
GAP = [math.exp(w) - 1 - w for w in W]
assert abs(GAP[0] - 0.718) < 1e-3 and abs(GAP[1] - 0.0499) < 1e-3 and abs(GAP[2] - 0.0052) < 1e-4

ALT = ("Three square panels around the point (0, 1). In each, the curve y = e to the x and the straight line "
       "y = 1 + x. In the first panel, x from -1 to 1, the curve bends away from the line at both ends. In the second, "
       "x from -0.3 to 0.3, the two are close. In the third, x from -0.1 to 0.1, they look like one line.")


@figure("s24-rfc-zoom", size=(FULL, 1.75), panels=3, aspect="equal", share=False, alt=ALT)
def zoom(a, b, c):
    for cv, w in zip((a, b, c), W):
        cv.path([(-w, 1 - w), (w, 1 - w), (w, 1 + w), (-w, 1 + w)], closed=True, color="muted", width=0.4)
        cv.view(-w, w, 1 - w, 1 + w)
        cv.function(math.exp, -w, w)
        cv.segment((-w, 1 - w), (w, 1 + w), color="ink", width=0.7)
        cv.point((0, 1), color="ink", r=1.4)
        cv.caption = f"$-{w:g} \\le x \\le {w:g}$"
