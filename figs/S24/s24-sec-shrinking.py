"""S24, Chapter 9, fig:sec-shrinking (02-sec-shrinking.md).

Secants of y = x^2 through (1, 1) to the points at x = 2, 1.5, 1.25 (right) and x = 0, 0.5 (left). Their slopes
2 + h are 3, 2.5, 2.25, 1 and 1.5, and they turn towards the dashed tangent y = 2x - 1 of slope 2.
"""
from mhb.figlib import WIDE, figure

XS = (2.0, 1.5, 1.25, 0.0, 0.5)
SLOPES = [((x * x) - 1) / (x - 1) for x in XS]
assert SLOPES == [3.0, 2.5, 2.25, 1.0, 1.5]
assert all(abs(m - (2 + (x - 1))) < 1e-12 for m, x in zip(SLOPES, XS))

ALT = ("The parabola y = x squared for x from -0.2 to 2.2, with the point (1, 1). Five thin lines pass through (1, 1) "
       "and second points of the parabola at x = 2, 1.5, 1.25, 0 and 0.5. They fan around a dashed line of slope 2 "
       "through (1, 1), which touches the parabola there.")

Y0, Y1 = -0.6, 4.6


def clip(m, x0, x1):
    """The part of the line through (1, 1) with slope m over [x0, x1], cut to the band Y0 <= y <= Y1."""
    xa = max(x0, 1 + (Y0 - 1) / m if m > 0 else x0)
    xb = min(x1, 1 + (Y1 - 1) / m if m > 0 else x1)
    return (xa, 1 + m * (xa - 1)), (xb, 1 + m * (xb - 1))


@figure("s24-sec-shrinking", size=(WIDE, 2.6), aspect="auto", alt=ALT)
def shrinking(c):
    c.axes(-0.3, 2.3, -0.6, 4.6, xticks=[1, 2], yticks=[1, 2, 3, 4])
    c.function(lambda x: x * x, -0.2, 2.12)
    for x, m in zip(XS, SLOPES):
        p, q = clip(m, -0.1, 2.25)
        c.segment(p, q, color="muted", width=0.7)
        c.point((x, x * x), color="muted", r=1.4)
    p, q = clip(2.0, -0.1, 2.25)
    c.segment(p, q, color="ink", dash="dashed", width=1.0)
    c.point((1, 1), color="ink")
    c.text((2.2, 4.6), "slope 3", pos="right", size="footnotesize", color="muted")
    c.text(q, "slope 2", pos="right", size="footnotesize")
    c.text((2.25, 2.25), "slope 1", pos="right", size="footnotesize", color="muted")
