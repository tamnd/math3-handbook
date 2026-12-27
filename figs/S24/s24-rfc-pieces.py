"""S24, Chapter 12, fig:rfc-pieces (01-rfc-sketch.md).

Sketching y = x^2 e^(-x) from its pieces. (a) What we know before any table: the graph passes through (0, 0), it lies
above the x-axis everywhere else (the band below the axis is shaded as forbidden), it climbs steeply on the left, and
it sinks towards the x-axis on the right. (b) The table of values as dots, joined by a smooth curve. The highest
point for x >= 0 is (2, 4/e^2) = (2, 0.541), and the graph touches the x-axis at the lowest point (0, 0).
"""
import math

from mhb.figlib import FULL, figure

f = lambda x: x * x * math.exp(-x)
TABLE = [-0.5, 0, 0.5, 1, 1.5, 2, 2.5, 3, 4, 5, 6, 8]
assert abs(f(-0.5) - 0.412) < 1e-3 and abs(f(1) - 0.368) < 1e-3 and abs(f(3) - 0.448) < 1e-3
assert all(f(x) <= f(2) for x in TABLE if x >= 0)
assert f(8) < 0.022

ALT = ("Two panels with x from -1 to 8 and y from 0 to 1.6. Panel a: a shaded band below the x-axis, a dot at the "
       "origin, a short steep stroke at the upper left near the y-axis, and a short flat stroke near the x-axis on "
       "the right, with the words 'positive for x not 0' above the axis and 'never below the axis' in the band. "
       "Panel b: dots at the table values, such as 0.41 at x = -0.5, 0.37 at x = 1, 0.54 at x = 2, 0.45 at x = 3 and "
       "0.02 at x = 8, joined by a smooth curve with a hump at x = 2.")


@figure("s24-rfc-pieces", size=(FULL, 1.9), panels=2, aspect="auto", alt=ALT)
def pieces(a, b):
    a.axes(-1, 8.2, 0, 1.6, xticks=(), yticks=[0.5, 1, 1.5], over=0.3, origin=(-1, 0), zero="")
    b.axes(-1, 8.2, 0, 1.6, xticks=[2, 4, 6, 8], yticks=[0.5, 1, 1.5], over=0.3, origin=(-1, 0), zero="")
    a.region([(-1, 0), (8.2, 0), (8.2, -0.22), (-1, -0.22)], color="muted", k=0.8)
    a.point((0, 0), color="accent", r=1.8)
    a.curve([(x, f(x)) for x in [-0.78 + 0.01 * k for k in range(40)]], color="accent")
    a.curve([(x, f(x)) for x in [5 + 0.05 * k for k in range(65)]], color="accent")
    a.label((3.6, 0.8), "positive for $x \\neq 0$", math=False, size="footnotesize")
    a.label((3.6, -0.11), "never below the axis", pos="center", math=False, size="footnotesize")   # inside the band
    a.caption = "the pieces"
    b.function(f, -0.78, 8.2)
    for x in TABLE:
        b.point((x, f(x)), color="ink", r=1.4)
    b.label((2, f(2)), "(2,\\ 0.541)", pos="above", size="footnotesize")
    b.caption = "the table, joined"
