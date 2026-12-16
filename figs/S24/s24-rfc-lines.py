"""S24, Chapter 12, fig:rfc-lines (04-rfc-approximation.md).

Four curves and their linear approximations at x = 0, for x from -0.9 to 1.5: sqrt(1 + x) with 1 + x/2, sin x with
x, e^x with 1 + x, and ln(1 + x) with x. Near 0 each curve hugs its line; farther out the curve bends away. Each line
lies on one side of its curve: above sqrt(1 + x) and ln(1 + x), below e^x, and above sin x for x > 0.
"""
import math

from mhb.figlib import FULL, figure

CASES = ((lambda x: math.sqrt(1 + x), lambda x: 1 + x / 2, "\\sqrt{1 + x}", (-0.5, 2.0)),
         (math.sin, lambda x: x, "\\sin x", (-1.0, 1.5)),
         (math.exp, lambda x: 1 + x, "e^x", (-0.2, 4.0)),
         (lambda x: math.log(1 + x), lambda x: x, "\\ln(1 + x)", (-2.0, 1.5)))
XS = [-0.9 + 0.01 * k for k in range(241)]
assert all(CASES[0][1](x) >= CASES[0][0](x) - 1e-12 for x in XS)
assert all(CASES[2][1](x) <= CASES[2][0](x) + 1e-12 for x in XS)
assert all(CASES[3][1](x) >= CASES[3][0](x) - 1e-12 for x in XS)

ALT = ("Four panels, each with a curve and a straight line that touch at x = 0. The square root of 1 + x with the "
       "line 1 + x/2 above it; sin x with the line y = x; e to the x with the line 1 + x below it; the logarithm of "
       "1 + x with the line y = x above it. Near x = 0 the curve and the line are close; away from 0 they separate.")


@figure("s24-rfc-lines", size=(FULL, 1.6), panels=4, aspect="auto", share=False, alt=ALT)
def lines(a, b, c, d):
    for cv, (f, g, name, (y0, y1)) in zip((a, b, c, d), CASES):
        cv.axes(-0.9, 1.5, y0, y1, xticks=[1], yticks=(), over=0.12, zero="")
        cv.view(-0.95, 1.65, y0, y1 + 0.15)
        cv.function(f, -0.9, 1.5, ymax=max(abs(y0), abs(y1)))
        cv.function(g, -0.9, 1.5, color="ink", width=0.7, ymax=max(abs(y0), abs(y1)))
        cv.caption = f"${name}$"
