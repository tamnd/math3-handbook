"""S24, Chapter 10, fig:are-slivers (01-are-rectangles.md).

Why R_n - L_n = (f(b) - f(a)) (b - a) / n for an increasing f. Panel a: the parts of the right rectangles above the
left ones (the slivers), for y = x^2 on [0, 1] and n = 6. Panel b: the slivers slid right into one column of width 1/6
and height f(1) - f(0) = 1.
"""
from mhb.figlib import WIDE, figure

N = 6
f = lambda x: x * x
SL = [(f(k / N), f((k + 1) / N)) for k in range(N)]
# The slivers stack without gaps into the column from f(0) to f(1).
assert all(abs(SL[k][1] - SL[k + 1][0]) < 1e-12 for k in range(N - 1)) and SL[0][0] == 0 and SL[-1][1] == 1

ALT = ("Two panels with the parabola y = x squared on [0, 1] and six strips of width 1/6. Left panel: the left "
       "rectangles are outlined, and on top of each a shaded sliver reaches up to the height of the right rectangle. "
       "Right panel: the six slivers are slid to the right, into the last strip, where they stack into one column of "
       "width 1/6 and height 1.")


def frame(c):
    c.axes(0, 1.1, 0, 1.1, xticks=[1], yticks=[1], over=0.12)
    c.function(f, 0, 1.05)


@figure("s24-are-slivers", size=(WIDE, 2.3), panels=2, alt=ALT)
def slivers(a, b):
    for k, (lo, hi) in enumerate(SL):
        x0, x1 = k / N, (k + 1) / N
        a.polygon([(x0, 0), (x1, 0), (x1, lo), (x0, lo)], color="muted", width=0.5)
        a.region([(x0, lo), (x1, lo), (x1, hi), (x0, hi)], edge="ink", width=0.5)
        b.region([(1 - 1 / N, lo), (1, lo), (1, hi), (1 - 1 / N, hi)], edge="ink", width=0.5)
    frame(a)
    frame(b)
    b.brace((1, 1), (1, 0), "1", size="footnotesize")
    b.brace((1 - 1 / N, 1.0), (1, 1.0), "\\frac{1}{6}", size="footnotesize")
    a.caption = "$R_6 - L_6$"
    b.caption = "the slivers in one column"
