"""G7, Chapter 11, fig:cubs-point. The section by the tangent plane at a point on one, two or three lines.

The program checks that each section is a cubic form that is singular at p = (0, 0), and that only the third one has
multiplicity 3 there.
"""

import numpy as np

from mhb.figlib import FULL, figure

one = lambda x, y: y * ((x - 0.75) ** 2 + (y - 0.55) ** 2 - 0.75 ** 2 - 0.55 ** 2)      # a line and a circle
two = lambda x, y: y * (y - 1.3 * x) * (x + 1.1 * y - 1.25)
three = lambda x, y: y * (y - 1.5 * x) * (y + 1.2 * x)
for f, mult in ((one, 2), (two, 2), (three, 3)):
    t = np.linspace(0.1, 0.9, 12)
    c = [np.polynomial.polynomial.polyfit(t, [f(s * u, s * v) for s in t], 3) for u, v in ((1, 0.3), (0.2, 1), (-1, 0.7))]
    assert all(abs(k[:mult]).max() < 1e-6 for k in c) and any(abs(k[mult]) > 1e-3 for k in c)

ALT = ("Three pictures. First a horizontal line through a point p and a circle that also passes through p. Second two "
       "lines through p and a third line that misses p. Third three lines that all pass through p.")
BOX = (-1.25, 1.95, -0.95, 1.6)


@figure("g7-cubs-point", size=(FULL, 1.75), panels=3, alt=ALT)
def point(cvs):
    for cv in cvs:
        cv.view(*BOX)
    a, b, c = cvs
    a.line((0, 0), (1, 0), color="accent", width=1.6)
    r = np.hypot(0.75, 0.55)
    a.path([(0.75 + r * np.cos(t), 0.55 + r * np.sin(t)) for t in np.linspace(0, 2 * np.pi, 121)], color="ink", width=1.0,
           closed=True)
    b.line((0, 0), (1, 0), color="accent", width=1.6)
    b.line((0, 0), (1, 1.3), color="accent", width=1.6)
    b.line((1.25, 0), (0.15, 1), color="ink", width=1.0)
    for q in ((1, 0), (1, 1.5), (1, -1.2)):
        c.line((0, 0), q, color="accent", width=1.6)
    for cv, pos, n in zip(cvs, ("below left", "below", "below"), ("one line", "two lines", "three lines")):
        cv.point((0, 0), "p", pos=pos, color="ink", r=2.2)
        cv.caption = n
