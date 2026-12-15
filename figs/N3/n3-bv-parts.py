"""N3, Chapter 12, fig:bv-parts.

Integration by parts as areas. The curve t -> (alpha(t), f(t)) for t in [0, 2], with alpha(t) = 2t - t^2/2 and
f(t) = t^2/2 + t/4, cuts the rectangle [0, 2] x [0, 2.5] in two parts. The part below the curve has the area
int f d(alpha) = 1, and the part to its left has the area int alpha df = 4. Together they fill the rectangle of area 5.

The method: the program samples the curve, computes both areas with the shoelace formula, and checks them against
the exact values 1 and 4.
"""

from mhb.figlib import FULL, figure


def gam(t):
    return (2 * t - t * t / 2, t * t / 2 + t / 4)


N = 2000
CURVE = [gam(2 * i / N) for i in range(N + 1)]
BELOW = CURVE + [(2.0, 0.0)]
LEFT = CURVE + [(0.0, 2.5)]


def area(pts):
    s = 0.0
    for i in range(len(pts)):
        x0, y0 = pts[i]
        x1, y1 = pts[(i + 1) % len(pts)]
        s += x0 * y1 - x1 * y0
    return abs(s) / 2


assert gam(2) == (2.0, 2.5)
assert abs(area(BELOW) - 1) < 1e-5 and abs(area(LEFT) - 4) < 1e-5
ALT = ("A rising curve from the origin to the corner (2, 2.5) of a rectangle. It starts nearly flat and ends "
       "vertical. The thin region below it is shaded and marked 1, and the larger region to its left is shaded in a "
       "second colour and marked 4.")


@figure("n3-bv-parts", size=(FULL * 0.6, 2.7), aspect="equal", alt=ALT)
def parts(a):
    a.axes(0, 2.4, 0, 2.9, xlabel=r"\alpha", ylabel="f", xticks=[1, 2], yticks=[1, 2])
    a.region(BELOW, color="series1", edge=None)
    a.region(LEFT, color="series2", edge=None)
    a.polygon([(0, 0), (2, 0), (2, 2.5), (0, 2.5)], color="muted", width=0.6)
    a.curve(CURVE, color="ink", width=1.2)
    a.label((1.55, 0.35), r"1", size="footnotesize")
    a.label((0.75, 1.6), r"4", size="footnotesize")
