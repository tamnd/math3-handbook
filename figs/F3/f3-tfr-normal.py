"""F3, Chapter 4, fig:tfr-normal. A schematic picture of a normal function f: its graph rises, has no jumps, and stays
on or above the diagonal y = x. It touches the diagonal at the fixed points, where f(beta) = beta.

The ordinals are not real numbers, so the picture is a model on the real line: f(x) = x + 0.5 sin^2(pi x / 3). The
program checks that f is increasing, that f(x) >= x, and that the fixed points in [0, 7.5] are 0, 3 and 6.
"""

import math

from mhb.figlib import FULL, figure, tint


def f(x):
    return x + 0.5 * math.sin(math.pi * x / 3) ** 2


XS = [i * 7.5 / 600 for i in range(601)]
assert all(f(a) < f(b) for a, b in zip(XS, XS[1:]))
assert all(f(x) >= x for x in XS)
FIX = [x for x in XS if abs(f(x) - x) < 1e-12]
assert [round(x, 6) for x in FIX] == [0.0, 3.0, 6.0]

ALT = ("Axes with a dashed diagonal line y = alpha and, in the accent colour, a rising wavy curve that lies on or "
       "above the diagonal. The curve touches the diagonal at three points, marked as dots, where f(beta) = beta.")


@figure("f3-tfr-normal", size=(FULL * 0.6, 2.2), alt=ALT)
def normal(c):
    c.axes(0, 7.6, 0, 7.8, xlabel=r"\alpha", ylabel="", xticks=(), yticks=(), zero="")
    c.path([(0.0, 0.0), (7.6, 7.6)], color="ink", width=0.5, dash="dashed")
    c.label((7.6, 7.6), "y = \\alpha", pos="right", size="small")
    c.function(f, 0.0, 7.5, n=300, color="accent")
    c.label((7.5, f(7.5)), "f", pos="above left", color="accent")
    for k, x in enumerate(FIX):
        c.point((x, x), color="ink", r=2.0)
        if k:
            c.label((x, x), rf"f(\beta_{k}) = \beta_{k}", pos="below right", size="small")
