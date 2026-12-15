"""S15, Chapter 8, fig:qf-family (02-qf-discriminant.md).

The graphs of y = x^2 + kx + 9 for k = -8, -6, -4 on one set of axes: the first crosses the x-axis at 4 +- sqrt 7,
the second touches it at 3, the third stays above it.
"""
from math import sqrt

from mhb.figlib import WIDE, figure

KS = [(-8, "accent"), (-6, "ink"), (-4, "muted")]
assert all(k * k - 36 == d for (k, _), d in zip(KS, (28, 0, -20)))


@figure("s15-qf-family", size=(WIDE, 2.4), aspect="auto", alt="Three cup-shaped graphs on one set of axes. The lowest one, for k = -8, crosses the x-axis twice, near 1.35 and 6.65. The middle one, for k = -6, touches the x-axis at 3. The highest one, for k = -4, stays above the x-axis.")
def family(c):
    c.axes(-0.5, 7.5, -8, 10.5, xticks=[1, 2, 3, 4, 5, 6, 7], yticks=[-6, -3, 3, 6, 9], grid=True)
    for k, col in KS:
        f = lambda x, k=k: x * x + k * x + 9
        h = -k / 2
        top = 9.5 - f(h)
        x1 = min(7.3, h + sqrt(top))
        c.function(f, max(-0.4, h - sqrt(top)), x1, color=col)
        c.label((x1, f(x1)), f"k = {k}", pos="right", size="footnotesize", color=col)
    for r in (4 - sqrt(7), 4 + sqrt(7)):
        c.point((r, 0), color="accent")
    c.point((3, 0), color="ink")
