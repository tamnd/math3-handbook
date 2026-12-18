"""N6, Chapter 8, fig:lsp-inclusions. Powers of x near 0 and near infinity.

Left: x^(-1/2) (blue, series1) and its square x^(-1) (orange, series2, dashed) on (0, 1], cut at the height 6. The
first has area 2, the second infinite area. Right: x^(-1) (blue) and its square x^(-2) (orange, dashed) on [1, 8].
On [1, infinity) the first has infinite area and the second area 1.

The program checks the areas with the antiderivatives, and the growth of the areas of x^(-1) on [eps, 1] and [1, R].
"""

import math

from mhb.figlib import FULL, figure


def area_power(a, lo, hi):
    """The area under x^(-a) on [lo, hi], from the antiderivative."""
    if a == 1:
        return math.log(hi / lo)
    return (hi ** (1 - a) - lo ** (1 - a)) / (1 - a)


assert abs(area_power(0.5, 1e-12, 1) - 2) < 1e-5            # x^(-1/2) on (0, 1]: area 2
assert abs(area_power(2, 1, 1e12) - 1) < 1e-11              # x^(-2) on [1, infinity): area 1
assert area_power(1, 1e-9, 1) > 20 and area_power(1, 1, 1e9) > 20   # x^(-1) grows like log on both sides
mid = sum((0.001 * (i + 0.5)) ** -2 for i in range(1000, 8000)) * 0.001
assert abs(mid - area_power(2, 1, 8)) < 1e-6                # a midpoint sum agrees on [1, 8]


YMAX = 6.0

ALT = ("Two panels. Left: on the interval from 0 to 1, two decreasing curves that rise without bound near 0; the "
       "dashed one, 1 over x, rises faster than the solid one, 1 over the square root of x. Right: on the interval "
       "from 1 to 8, two decreasing curves from height 1; the dashed one, 1 over x squared, falls to 0 much faster "
       "than the solid one, 1 over x.")


@figure("n6-lsp-inclusions", size=(FULL * 0.95, 1.8), panels=2, share=False, aspect="auto", alt=ALT)
def inclusions(left, right):
    left.axes(0, 1.1, 0, YMAX + 0.8, xlabel="x", ylabel="", xticks=[1], yticks=[1, 2, 4, 6], over=0.08)
    left.function(lambda x: x ** -0.5, 1 / YMAX ** 2, 1, n=300, color="series1", width=1.2)
    left.function(lambda x: 1 / x, 1 / YMAX, 1, n=300, color="series2", width=1.2, dash="dashed")
    left.label((0.45, 0.45 ** -0.5), "x^{-1/2}", pos="below left", size="footnotesize", color="series1")
    left.label((0.3, 1 / 0.3), "x^{-1}", pos="above right", size="footnotesize", color="series2")
    left.caption = r"near $0$"
    right.axes(0, 8.5, 0, 1.2, xlabel="x", ylabel="", xticks=[1, 4, 8], yticks=[0.5, 1], over=0.4)
    right.function(lambda x: 1 / x, 1, 8, n=300, color="series1", width=1.2)
    right.function(lambda x: x ** -2, 1, 8, n=300, color="series2", width=1.2, dash="dashed")
    right.label((3, 1 / 3), "x^{-1}", pos="above right", size="footnotesize", color="series1")
    right.label((2, 0.25), "x^{-2}", pos="below left", size="footnotesize", color="series2")
    right.caption = r"near $\infty$"
