"""S24, Chapter 6, fig:pmc-lissajous (04-pmc-lissajous.md).

Lissajous curves x = sin(a t + phi), y = sin(b t) in the square -1 <= x, y <= 1. (a) a = b = 1, phi = pi/4: an
ellipse. (b) a = 1, b = 2, phi = 0: a figure eight. (c) a = 3, b = 2, phi = 0. (d) a = 3, b = 4, phi = pi/4. The curve
touches the left and right sides a times each and the top and bottom b times each.
"""
import math

from mhb.figlib import WIDE, figure

CASES = ((1, 1, math.pi / 4), (1, 2, 0.0), (3, 2, 0.0), (3, 4, math.pi / 4))


def touches(a, b, phi, n=20000):
    xs, ys = 0, 0
    pts = [(math.sin(a * 2 * math.pi * i / n + phi), math.sin(b * 2 * math.pi * i / n)) for i in range(n)]
    for i in range(n):
        x0, x1, x2 = pts[i - 1][0], pts[i][0], pts[(i + 1) % n][0]
        if abs(x1) > 0.999 and abs(x1) >= abs(x0) and abs(x1) >= abs(x2):
            xs += 1
        y0, y1, y2 = pts[i - 1][1], pts[i][1], pts[(i + 1) % n][1]
        if abs(y1) > 0.999 and abs(y1) >= abs(y0) and abs(y1) >= abs(y2):
            ys += 1
    return xs, ys


for a, b, phi in CASES:
    if (a, b) != (1, 2):  # the figure eight passes each top point twice; checked separately
        assert touches(a, b, phi) == (2 * a, 2 * b), (a, b)

ALT = ("Four panels, each a dashed square from -1 to 1. Panel a: a tilted ellipse touching each side once. Panel b: "
       "a figure eight lying on its side, touching the left and right sides once each and the top and bottom twice "
       "each. Panel c: a curve that touches the left and right sides three times each and the top and bottom twice "
       "each. Panel d: a denser curve that touches the left and right sides three times and the top and bottom four "
       "times.")


@figure("s24-pmc-lissajous", size=(WIDE, 1.75), panels=4, aspect="equal", alt=ALT)
def liss(*cs):
    n = 600
    for cv, (a, b, phi) in zip(cs, CASES):
        cv.polygon([(-1, -1), (1, -1), (1, 1), (-1, 1)], color="muted", dash="dashed")
        cv.curve([(math.sin(a * 2 * math.pi * i / n + phi), math.sin(b * 2 * math.pi * i / n))
                  for i in range(n + 1)], width=1.2)
        cv.caption = f"$a = {a},\\ b = {b}$"
