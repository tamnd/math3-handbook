"""S14, Chapter 1, fig:fn-plot. (a) The points of y = 3x + 1 for x = 0 to 4: each step goes 1 across and 3 up, the
same every time. (b) The points of the area y = x^2 of a square of side x: the steps up are 1, 3, 5, 7."""

from mhb.figlib import FULL, figure
from _s14 import dot, plane


@figure("s14-fn-plot", size=(FULL * 0.95, 2.9), alt="Two graphs. (a) Points (0, 1), (1, 4), (2, 7), (3, 10), (4, 13) with small steps drawn between them, each 1 across and 3 up; the points are in a straight row. (b) Points (0, 0), (1, 1), (2, 4), (3, 9), (4, 16) with steps 1 across and 1, 3, 5, 7 up; the points bend upwards.")
def plot(c):
    for k, (f, title, shift) in enumerate([(lambda x: 3 * x + 1, r"\text{(a) } y = 3x + 1", 0.0),
                                           (lambda x: x * x, r"\text{(b) the area of a square}", 4.3)]):
        P = plane(c, 0, 4, 0, 16, ux=0.62, uy=0.15, xstep=1, ystep=2, xevery=1, yevery=2, at=(shift, 0))
        pts = [(x, f(x)) for x in range(5)]
        for (x1, y1), (x2, y2) in zip(pts, pts[1:]):
            c.path([P((x1, y1)), P((x2, y1)), P((x2, y2))], color="muted", width=0.6, dash="dashed")
            c.label(P((x2, (y1 + y2) / 2)), str(y2 - y1), pos="right", size="scriptsize", color="muted", gap=1.5)
        for p in pts:
            dot(c, P, p, r=2.2)
        c.label(P((2, -3.2)), title, pos="below", size="footnotesize")
