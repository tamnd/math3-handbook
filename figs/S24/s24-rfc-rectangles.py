"""S24, Chapter 12, fig:rfc-rectangles (03-rfc-slope-area.md).

The area under y = 2^x from 0 to 1, between two sums of four rectangles of width 1/4. (a) The left sum uses the heights
at the left ends, 2^0, 2^(1/4), 2^(1/2), 2^(3/4); its rectangles lie under the curve, total 1.321. (b) The right sum
uses the heights at the right ends; its rectangles stick out above the curve, total 1.571. The area, 1/ln 2 = 1.443,
lies between, and the two sums differ by (2 - 1)/4 = 0.25.
"""
import math

from mhb.figlib import FULL, figure

N = 4
L = sum(2 ** (k / N) for k in range(N)) / N
R = sum(2 ** (k / N) for k in range(1, N + 1)) / N
assert abs(L - 1.3213) < 1e-4 and abs(R - 1.5713) < 1e-4 and abs(R - L - 0.25) < 1e-12
assert L < 1 / math.log(2) < R

ALT = ("Two panels, each with the curve y = 2 to the x for x from 0 to 1.15 and four rectangles of width 1/4 on the "
       "interval from 0 to 1. Panel a: the rectangles take their heights at the left ends and stay under the curve, "
       "with total area 1.321. Panel b: they take their heights at the right ends and reach over the curve, with "
       "total area 1.571.")


@figure("s24-rfc-rectangles", size=(FULL, 1.9), panels=2, aspect="auto", alt=ALT)
def rectangles(a, b):
    for cv, off, name, tot in ((a, 0, "left sum", L), (b, 1, "right sum", R)):
        cv.axes(0, 1.2, 0, 2.2, xticks=[0.25, 0.5, 0.75, 1], yticks=[1, 2], over=0.08,
                xticklabels=["\\frac14", "\\frac12", "\\frac34", "1"])
        for k in range(N):
            x0, x1 = k / N, (k + 1) / N
            hgt = 2 ** ((k + off) / N)
            cv.region([(x0, 0), (x1, 0), (x1, hgt), (x0, hgt)], k=0.75, edge="ink", width=0.5)
        cv.function(lambda x: 2 ** x, 0, 1.15, color="ink")
        cv.caption = f"{name}: ${tot:.3f}$"
