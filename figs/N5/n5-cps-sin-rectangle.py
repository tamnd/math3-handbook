"""N5, Chapter 2, fig:cps-sin-rectangle.

(a) The rectangle -pi/2 <= x <= pi/2, 0 <= y <= 1 with a grid. (b) Its image under sin z, the upper half of the
ellipse with the semi-axes cosh 1 = 1.543 and sinh 1 = 1.175. Horizontal lines go to half ellipses with the foci
+-1, vertical lines to arcs of hyperbolas with the same foci.

The method: the program checks the semi-axes, and the focal properties: on the image of y = c the sum of the
distances to +-1 is 2 cosh c, and on the image of x = c the difference is 2 |sin c|.
"""

import cmath
import math

from mhb.figlib import FULL, figure

YS = (0.25, 0.5, 0.75, 1.0)
XS = [k * math.pi / 8 for k in range(-4, 5)]
assert (round(math.cosh(1), 3), round(math.sinh(1), 3)) == (1.543, 1.175)
assert abs(cmath.sin(complex(math.pi / 2, 1)) - math.cosh(1)) < 1e-12
assert abs(cmath.sin(complex(0, 1)) - 1j * math.sinh(1)) < 1e-12
for c in YS:
    for x in XS:
        w = cmath.sin(complex(x, c))
        assert abs(abs(w - 1) + abs(w + 1) - 2 * math.cosh(c)) < 1e-12
for c in XS:
    for y in YS:
        w = cmath.sin(complex(c, y))
        assert abs(abs(abs(w - 1) - abs(w + 1)) - 2 * abs(math.sin(c))) < 1e-12
TT = [i / 200 for i in range(201)]
COL_H, COL_V = "series1", "series2"
ALT = ("Left: a rectangle from -pi/2 to pi/2 wide and 0 to 1 high, with four horizontal and nine vertical grid "
       "lines. Right: its image, the upper half of an ellipse from -1.54 to 1.54 and up to 1.18, filled with half "
       "ellipses and arcs of hyperbolas through the points of the interval from -1 to 1.")


@figure("n5-cps-sin-rectangle", size=(FULL, 1.9), panels=2, share=False, aspect="equal", alt=ALT)
def rect(a, b):
    a.view(-1.85, 1.85, -0.3, 1.35)
    a.axes(-1.8, 1.8, -0.2, 1.3, xlabel="x", ylabel="y", xticks=[-math.pi / 2, math.pi / 2],
           xticklabels=[r"-\pi/2", r"\pi/2"], yticks=[1])
    for y in YS:
        a.segment((-math.pi / 2, y), (math.pi / 2, y), color=COL_H, width=0.6)
    for x in XS:
        a.segment((x, 0), (x, 1), color=COL_V, width=0.6)
    a.segment((-math.pi / 2, 0), (math.pi / 2, 0), color="ink", width=0.9)
    a.caption = r"the rectangle"
    b.view(-1.85, 1.85, -0.3, 1.35)
    b.axes(-1.8, 1.8, -0.2, 1.3, xlabel=r"\operatorname{Re}", ylabel=r"\operatorname{Im}", xticks=[-1, 1],
           yticks=[1])
    for y in YS:
        pts = [cmath.sin(complex(-math.pi / 2 + math.pi * t, y)) for t in TT]
        b.curve([(w.real, w.imag) for w in pts], color=COL_H, width=0.6)
    for x in XS:
        pts = [cmath.sin(complex(x, t)) for t in TT]
        b.curve([(w.real, w.imag) for w in pts], color=COL_V, width=0.6)
    b.segment((-1, 0), (1, 0), color="ink", width=0.9)
    b.point((-1, 0))
    b.point((1, 0))
    b.caption = r"the image under $\sin z$"
