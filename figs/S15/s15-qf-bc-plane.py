"""S15, Chapter 8, fig:qf-bc-plane (02-qf-discriminant.md).

The (b, c) plane with the parabola c = b^2/4. The region on and below it (equations with roots) is shaded. The
point (-4, 3) lies below the curve, and the point (-4, 4) on it.
"""
from mhb.figlib import WIDE, figure

B = 5.2
assert (-4) ** 2 - 4 * 3 > 0 and (-4) ** 2 - 4 * 4 == 0


@figure("s15-qf-bc-plane", size=(WIDE, 2.4), aspect="auto", alt="Axes labelled b and c with a cup-shaped curve c = b squared over 4 through the origin. The region below the curve is shaded and labelled two roots. The region above is labelled no root. A point (-4, 3) lies in the shaded region, and a point (-4, 4) lies on the curve.")
def bcplane(c):
    c.axes(-5.5, 5.5, -3.5, 7.5, xlabel="b", ylabel="c", xticks=[-4, -2, 2, 4], yticks=[-2, 2, 4, 6], grid=True)
    xs = [-B + 2 * B * k / 200 for k in range(201)]
    c.region([(-B, -3.5)] + [(x, x * x / 4) for x in xs] + [(B, -3.5)], color="accent", k=0.88)
    c.curve([(x, x * x / 4) for x in xs], color="accent")
    c.point((-4, 3), "(-4, 3)", pos="below", color="ink")
    c.point((-4, 4), "(-4, 4)", pos="left", color="accent")
    c.text((2.8, -2.2), "two roots", pos="center", size="footnotesize")
    c.text((2.0, 5.8), "no root", pos="center", size="footnotesize")
    c.label((4.2, 4.41), r"c = \frac{b^2}{4}", pos="right", size="footnotesize", color="accent")
