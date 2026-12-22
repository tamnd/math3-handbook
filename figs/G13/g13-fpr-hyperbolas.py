"""G13, Chapter 4, fig:fpr-hyperbolas. The real points of the curves xy = t for five values of t."""

from fractions import Fraction

from mhb.figlib import FULL, figure

R = 2.0
VALUES = [(Fraction(-1), "-1"), (Fraction(-1, 4), "-1/4"), (Fraction(0), "0"), (Fraction(1, 4), "1/4"), (Fraction(1), "1")]


def branch(t):
    """The branch of xy = t with x > 0 in the square |x|, |y| <= R."""
    x0, n = abs(t) / Fraction(R), 80
    pts = [(float(x0) * (R / float(x0)) ** (k / n), 0.0) for k in range(n + 1)]
    pts = [(x, float(t) / x) for x, _ in pts]
    assert all(abs(x * y - float(t)) < 1e-12 and abs(y) <= R + 1e-9 for x, y in pts)
    return pts


ALT = ("Five pictures in a row for the values -1, -1/4, 0, 1/4 and 1 of t. For t = -1 and -1/4 the curve is a hyperbola in the "
       "second and the fourth quadrant, for 1/4 and 1 it is a hyperbola in the first and the third quadrant. For 1/4 it is closer "
       "to the axes than for 1. For t = 0 the curve is the two axes, with a dot at the point where they cross.")


@figure("g13-fpr-hyperbolas", size=(FULL, 1.5), panels=5, alt=ALT)
def hyperbolas(*canvases):
    for c, (t, name) in zip(canvases, VALUES):
        w, col = (1.2, "accent") if t == 0 else (0.5, "muted")
        c.segment((-R, 0), (R, 0), color=col, width=w)
        c.segment((0, -R), (0, R), color=col, width=w)
        if t == 0:
            c.point((0, 0), color="ink", r=2.0)
        else:
            pts = branch(t)
            c.curve(pts, width=1.2)
            c.curve([(-x, -y) for x, y in pts], width=1.2)
        c.label((0, -R - 0.65), f"t = {name}", pos="center", size="footnotesize")
