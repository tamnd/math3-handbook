"""A5, Chapter 3, fig:rcc-trisect. The angle of 60 degrees, its third, and the cubic x^3 - 3x - 1.

The roots of x^3 - 3x - 1 are 2 cos 20, 2 cos 140 and 2 cos 260 degrees. The program checks that they are roots,
that they are about 1.879, -1.532 and -0.347, and that the cubic has no rational root (only +-1 could be one).
"""

import math

from mhb.figlib import figure


def f(x):
    return x ** 3 - 3 * x - 1


ROOTS = [2 * math.cos(math.radians(t)) for t in (20, 140, 260)]
assert all(abs(f(r)) < 1e-12 for r in ROOTS)
assert [round(r, 3) for r in ROOTS] == [1.879, -1.532, -0.347]
assert f(1) != 0 and f(-1) != 0

ALT = ("Two panels. Left: a quarter of the unit circle with rays from 0 to 1, to e to the i pi over 3 at 60 degrees, "
       "and, highlighted, to e to the i pi over 9 at 20 degrees. Right: the graph of x cubed minus 3x minus 1 "
       "crossing the x axis at three marked points near minus 1.53, minus 0.35 and 1.88.")


@figure("a5-rcc-trisect", size=(5.3, 2.3), panels=2, share=False, ratios=(0.8, 1.2), alt=ALT)
def trisect(a, b):
    a.arc((0, 0), 1, 0, 90, color="muted", width=0.5)
    a.segment((0, 0), (1.15, 0), color="ink", width=0.7)
    p60 = (math.cos(math.pi / 3), math.sin(math.pi / 3))
    p20 = (math.cos(math.pi / 9), math.sin(math.pi / 9))
    a.segment((0, 0), p60, color="ink", width=0.7)
    a.segment((0, 0), p20, color="accent", width=1.0)
    a.angle((0, 0), (1, 0), p60, r=12)
    # the label of the 60 degree angle sits at 40 degrees, between the two rays, clear of the 20 degree ray
    a.label((0.34 * math.cos(math.radians(40)), 0.34 * math.sin(math.radians(40))), r"60^\circ", pos="center")
    a.angle((0, 0), (1, 0), p20, r=26, color="accent", label=r"20^\circ")
    a.point((1, 0), "1", pos="below", r=1.8)
    a.point(p60, r"e^{i\pi/3}", pos="above right", r=2.0)
    a.point(p20, r"e^{i\pi/9}", pos="right", r=2.2, color="accent", lcolor="ink")
    a.view(-0.15, 1.55, -0.2, 1.15)

    # the graph is drawn at half height, so that the panel is not too tall; the y ticks carry the true values
    b.axes(-2.2, 2.3, -2.1, 2.1, xlabel="x", ylabel="", xticks=(), yticks=(-1.5, 1.5), yticklabels=("-3", "3"),
           zero="")   # no 0 label: it sat on the curve
    b.function(lambda x: f(x) / 2, -2.2, 2.3, ymax=2.1)
    for r, pos in zip(ROOTS, ("above left", "above left", "below left")):
        b.point((r, 0), f"{r:.3f}", pos=pos, color="accent", r=2.2, lcolor="ink", size="footnotesize")
